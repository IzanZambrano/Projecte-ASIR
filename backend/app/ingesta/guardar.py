"""Guarda en la base de datos lo encontrado en las fuentes fiables.

Fuentes que se descargan automáticamente (las que tienen API pública):

    pubmed          PubMed (artículos de medicina y biomedicina)
    clinicaltrials  ClinicalTrials.gov (ensayos clínicos con pacientes)
    scielo          SciELO (artículos de acceso abierto, muchos en castellano)

Dialnet y Google Scholar no tienen API: la web enlaza a ellas con la búsqueda
preparada (ver app/ingesta/terminos.py).

Si un registro ya existe (misma fuente y mismo identificador) se actualizan sus
datos en vez de duplicarlo. Si el mismo artículo llega por dos fuentes (mismo
DOI), se queda el primero y el segundo se cuenta como "repetido".

Uso, desde la carpeta backend:

    python -m app.ingesta.guardar                       # todas las fuentes, 50 por fuente
    python -m app.ingesta.guardar 2000                  # carga inicial: hasta 2000 por fuente
    python -m app.ingesta.guardar 50 clinicaltrials     # solo una fuente

Además del título y los datos básicos descarga el resumen (abstract), separa
la información científica de los ensayos con pacientes y, si hay traductor
configurado (TRADUCTOR_URL), traduce título y resumen al español y al catalán.
"""

import sys

import psycopg

from app.config import settings
from app.db import conectar
from app.ingesta import clinicaltrials, pubmed, scielo, terminos
from app.ingesta.traducir import traducir_pendientes

# nombre corto -> (nombre en la tabla sources, web, función que busca)
FUENTES = {
    "pubmed": ("PubMed", "https://pubmed.ncbi.nlm.nih.gov/", pubmed.buscar),
    "clinicaltrials": ("ClinicalTrials.gov", "https://clinicaltrials.gov/", clinicaltrials.buscar),
    "scielo": ("SciELO", "https://scielo.org/", scielo.buscar),
}

SQL_FUENTE = """
INSERT INTO sources (name, url) VALUES (%(name)s, %(url)s)
ON CONFLICT (name) DO UPDATE SET name = EXCLUDED.name
RETURNING id
"""

# (xmax = 0) es verdadero si la fila se acaba de insertar y falso si se actualizó.
SQL_GUARDAR = """
INSERT INTO papers (id_externo, pmid, title, abstract, authors, journal, publication_date,
                    doi, url, source_id, tipo, estado_ensayo, fase, patrocinador)
VALUES (%(id_externo)s, %(pmid)s, %(title)s, %(abstract)s, %(authors)s, %(journal)s,
        %(publication_date)s, %(doi)s, %(url)s, %(source_id)s, %(tipo)s,
        %(estado_ensayo)s, %(fase)s, %(patrocinador)s)
ON CONFLICT (source_id, id_externo) DO UPDATE SET
    title            = EXCLUDED.title,
    -- si esta vez no llegó el resumen, se conserva el que ya había
    abstract         = COALESCE(EXCLUDED.abstract, papers.abstract),
    authors          = EXCLUDED.authors,
    journal          = EXCLUDED.journal,
    publication_date = EXCLUDED.publication_date,
    doi              = EXCLUDED.doi,
    url              = EXCLUDED.url,
    tipo             = COALESCE(EXCLUDED.tipo, papers.tipo),
    estado_ensayo    = EXCLUDED.estado_ensayo,
    fase             = EXCLUDED.fase,
    patrocinador     = EXCLUDED.patrocinador,
    updated_at       = CURRENT_TIMESTAMP
RETURNING id, (xmax = 0) AS nuevo
"""

SQL_PALABRA = """
INSERT INTO paper_keywords (paper_id, keyword) VALUES (%(id)s, %(k)s)
ON CONFLICT DO NOTHING
"""


def _cortar(texto: str | None, maximo: int) -> str | None:
    return (texto or "")[:maximo] or None


def _limpiar(articulo: dict, source_id: int) -> dict:
    """Adapta un artículo de cualquier fuente a las columnas de la tabla papers."""
    fecha = articulo.get("publication_date")
    return {
        "id_externo": articulo["id_externo"],
        "pmid": articulo.get("pmid"),
        "title": articulo.get("title") or "(sin título)",
        # None = no consultado; "" = la fuente no tiene resumen para este artículo
        "abstract": articulo.get("abstract"),
        "authors": articulo.get("authors") or None,
        "journal": _cortar(articulo.get("journal"), 200),
        # PubMed da "2024/01/15"; PostgreSQL prefiere "2024-01-15"
        "publication_date": fecha.replace("/", "-") if fecha else None,
        "doi": _cortar(articulo.get("doi"), 100),
        "url": articulo.get("url"),
        "source_id": source_id,
        "tipo": articulo.get("tipo"),
        "estado_ensayo": _cortar(articulo.get("estado_ensayo"), 40),
        "fase": _cortar(articulo.get("fase"), 60),
        "patrocinador": articulo.get("patrocinador"),
    }


def guardar(articulos: list[dict], fuente: str = "pubmed") -> dict:
    """Inserta o actualiza los artículos de una fuente. Devuelve cuántos de cada tipo."""
    nombre, url, _ = FUENTES[fuente]
    resultado = {"nuevos": 0, "actualizados": 0, "repetidos": 0, "descartados": 0, "errores": 0}

    with conectar() as conn:
        source_id = conn.execute(SQL_FUENTE, {"name": nombre, "url": url}).fetchone()["id"]

        for articulo in articulos:
            if terminos.es_otra_enfermedad(articulo.get("title"), articulo.get("abstract")):
                resultado["descartados"] += 1
                continue
            try:
                # Cada artículo en su propio savepoint: si uno falla
                # (p. ej. DOI repetido), los demás se guardan igualmente.
                with conn.transaction():
                    fila = conn.execute(SQL_GUARDAR, _limpiar(articulo, source_id)).fetchone()
                    for palabra in articulo.get("keywords") or []:
                        conn.execute(SQL_PALABRA, {"id": fila["id"], "k": palabra[:100]})
            except psycopg.errors.UniqueViolation as e:
                # Mismo DOI o PMID que un artículo de otra fuente: ya lo tenemos
                if e.diag.constraint_name in ("papers_doi_key", "papers_pmid_key"):
                    resultado["repetidos"] += 1
                else:
                    resultado["errores"] += 1
                    print(f"{nombre} {articulo.get('id_externo')}: {e}", file=sys.stderr)
                continue
            except psycopg.Error as e:
                resultado["errores"] += 1
                print(f"{nombre} {articulo.get('id_externo')}: {e}", file=sys.stderr)
                continue

            if fila["nuevo"]:
                resultado["nuevos"] += 1
            else:
                resultado["actualizados"] += 1

    return resultado


SQL_SIN_RESUMEN = "SELECT pmid FROM papers WHERE abstract IS NULL AND pmid IS NOT NULL LIMIT %(n)s"
SQL_PONER_RESUMEN = "UPDATE papers SET abstract = %(abstract)s, updated_at = CURRENT_TIMESTAMP WHERE pmid = %(pmid)s"


def completar_resumenes(maximo: int = 500) -> int:
    """Descarga el resumen de los artículos de PubMed guardados antes de tenerlo."""
    with conectar() as conn:
        pmids = [f["pmid"] for f in conn.execute(SQL_SIN_RESUMEN, {"n": maximo})]
    if not pmids:
        return 0
    resumenes = pubmed.obtener_abstracts(pmids)
    with conectar() as conn:
        for pmid in pmids:
            conn.execute(SQL_PONER_RESUMEN, {"pmid": pmid, "abstract": resumenes.get(pmid, "")})
    return len(pmids)


SQL_SIN_TIPO = "SELECT pmid FROM papers WHERE tipo IS NULL AND pmid IS NOT NULL LIMIT %(n)s"
SQL_PONER_TIPO = "UPDATE papers SET tipo = %(tipo)s WHERE pmid = %(pmid)s"


def clasificar_pendientes(maximo: int = 2000) -> int:
    """Separa en información / ensayo los artículos de PubMed guardados antes de este cambio."""
    with conectar() as conn:
        pmids = [f["pmid"] for f in conn.execute(SQL_SIN_TIPO, {"n": maximo})]
    if not pmids:
        return 0
    tipos = {a["pmid"]: a["tipo"] for a in pubmed.obtener_resumenes(pmids)}
    with conectar() as conn:
        for pmid in pmids:
            # Si PubMed ya no lo devuelve, se queda como información (no se reintenta cada día)
            conn.execute(SQL_PONER_TIPO, {"pmid": pmid, "tipo": tipos.get(pmid, "investigacion")})
    return len(pmids)


def fuentes_activas() -> list[str]:
    return [f.strip() for f in settings.ingesta_fuentes.split(",") if f.strip() in FUENTES]


def ejecutar(max_resultados: int = 50, fuentes: list[str] | None = None) -> dict:
    """Busca en cada fuente, guarda lo encontrado, lo clasifica y lo traduce.

    Cada fuente va por separado: si una falla (web caída, cambio de formato),
    las demás se guardan igualmente y el error queda anotado en el resultado.
    """
    resultado: dict = {"nuevos": 0, "actualizados": 0, "fuentes": {}}
    for fuente in fuentes or fuentes_activas():
        _, _, buscar = FUENTES[fuente]
        try:
            # ClinicalTrials tiene pocos ensayos: se repasan todos para tener su estado al día
            maximo = max(max_resultados, 200) if fuente == "clinicaltrials" else max_resultados
            res = guardar(buscar(maximo), fuente)
        except Exception as e:
            res = {"error": str(e)}
            print(f"Fuente {fuente}: {e}", file=sys.stderr)
        resultado["fuentes"][fuente] = res
        resultado["nuevos"] += res.get("nuevos", 0)
        resultado["actualizados"] += res.get("actualizados", 0)

    for paso, funcion in (("resumenes_completados", completar_resumenes),
                          ("clasificados", clasificar_pendientes)):
        try:
            resultado[paso] = funcion()
        except Exception as e:
            resultado[paso] = {"error": str(e)}
            print(f"{paso}: {e}", file=sys.stderr)

    # Si el traductor falla, los artículos ya están guardados: se traducirán
    # en la siguiente ejecución (o a mano con python -m app.ingesta.traducir)
    try:
        resultado["traducciones"] = traducir_pendientes()
    except Exception as e:
        resultado["traducciones"] = {"error": str(e)}
        print(f"Traducción: {e}", file=sys.stderr)
    return resultado


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 50
    elegidas = sys.argv[2:] or None
    for f in elegidas or []:
        if f not in FUENTES:
            sys.exit(f"Fuente desconocida: {f}. Opciones: {', '.join(FUENTES)}")
    print(ejecutar(n, elegidas))
