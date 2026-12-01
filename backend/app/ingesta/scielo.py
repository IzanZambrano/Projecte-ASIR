"""Artículos de SciELO (biblioteca de acceso abierto de Iberoamérica, España y Portugal).

SciELO no tiene una API de búsqueda documentada como PubMed, pero su buscador
(search.scielo.org, motor iAHx de BIREME) puede devolver los resultados en XML
añadiendo output=xml a la dirección, igual que la Biblioteca Virtual en Salud.
Si algún día cambian el formato, la ingesta de SciELO falla sola: PubMed y
ClinicalTrials.gov siguen funcionando.

Muchos artículos están en castellano o portugués: se guarda el título y el
resumen en inglés si existen y, si no, en el idioma original (el traductor
detecta el idioma solo, ver app/ingesta/traducir.py).

Prueba rápida (sin tocar la base de datos), desde la carpeta backend:

    python -m app.ingesta.scielo
"""

import re
from xml.etree import ElementTree

import httpx

from app.ingesta import terminos

BUSCADOR = "https://search.scielo.org/"

# Orden de preferencia de idiomas para el título y el resumen
IDIOMAS = ("en", "es", "pt")


def _campos(doc) -> dict[str, list[str]]:
    """<doc> de Solr -> {nombre_campo: [valores]}"""
    campos: dict[str, list[str]] = {}
    for nodo in doc:
        nombre = nodo.get("name")
        if not nombre:
            continue
        valores = [n.text for n in nodo.iter() if n is not nodo and n.text] if len(nodo) else [nodo.text]
        campos.setdefault(nombre, []).extend(v.strip() for v in valores if v and v.strip())
    return campos


def _primero(campos: dict, *nombres: str) -> str | None:
    for nombre in nombres:
        if campos.get(nombre):
            return campos[nombre][0]
    return None


def _fecha(valor: str | None) -> str | None:
    """'2019', '201903', '2019-03' o '20190315' -> '2019-03-15' (día 1 si falta)."""
    if not valor:
        return None
    digitos = re.sub(r"\D", "", valor)
    if len(digitos) < 4:
        return None
    anio, mes, dia = digitos[:4], digitos[4:6] or "01", digitos[6:8] or "01"
    if not ("01" <= mes <= "12"):
        mes = "01"
    if not ("01" <= dia <= "31"):
        dia = "01"
    return f"{anio}-{mes}-{dia}"


def _pid(identificador: str) -> str:
    """'S0004-282X2009000400001-scl' -> 'S0004-282X2009000400001'"""
    return re.sub(r"-[a-z]{3}$", "", identificador)


def leer_xml(xml: bytes) -> list[dict]:
    """Convierte la respuesta XML del buscador de SciELO en artículos."""
    raiz = ElementTree.fromstring(xml)
    articulos = []
    for doc in raiz.iter("doc"):
        c = _campos(doc)
        identificador = _primero(c, "id")
        titulo = _primero(c, *(f"ti_{i}" for i in IDIOMAS), "ti")
        if not identificador or not titulo:
            continue
        url = next((u for u in c.get("ur", []) if u.startswith("http")), None)
        articulos.append({
            "id_externo": _pid(identificador)[:50],
            "pmid": None,
            "title": titulo,
            "abstract": _primero(c, *(f"ab_{i}" for i in IDIOMAS), "ab") or "",
            "authors": ", ".join(c.get("au", [])) or None,
            "journal": _primero(c, "ta", "fo", "journal_title"),
            "publication_date": _fecha(_primero(c, "da", "publication_year", "year_cluster")),
            "doi": _primero(c, "doi"),
            "url": url or f"https://search.scielo.org/?q=id:{identificador}",
            "tipo": None,  # se decide en buscar()
        })
    return articulos


def leer_rss(xml: bytes) -> list[dict]:
    """Alternativa por si el buscador solo devuelve RSS (output=rss)."""
    raiz = ElementTree.fromstring(xml)
    articulos = []
    for item in raiz.iter("item"):
        enlace = (item.findtext("link") or "").strip()
        titulo = (item.findtext("title") or "").strip()
        if not enlace or not titulo:
            continue
        pid = re.search(r"pid=([^&]+)", enlace)
        articulos.append({
            "id_externo": (pid.group(1) if pid else enlace)[-50:],
            "pmid": None,
            "title": titulo,
            "abstract": re.sub(r"<[^>]+>", " ", item.findtext("description") or "").strip(),
            "authors": None,
            "journal": None,
            "publication_date": None,
            "doi": None,
            "url": enlace,
            "tipo": None,
        })
    return articulos


# Palabras que indican un ensayo o estudio con pacientes (en inglés, castellano
# y portugués). SciELO no clasifica los artículos como hace PubMed.
PATRON_ENSAYO = re.compile(
    r"clinical trial|randomi[sz]ed|ensayo cl[ií]nico|ensaio cl[ií]nico|phase (i{1,3}|[1-3])\b"
    r"|fase (i{1,3}|[1-3])\b|natural history study|estudio observacional|estudo observacional",
    re.IGNORECASE,
)


def clasificar(articulo: dict) -> str:
    texto = f"{articulo['title']} {articulo.get('abstract') or ''}"
    return "ensayo" if PATRON_ENSAYO.search(texto) else "investigacion"


def buscar(max_resultados: int = 50) -> list[dict]:
    """Artículos de SciELO sobre sarcoglicanopatías."""
    r = httpx.get(
        BUSCADOR,
        params={"q": terminos.SCIELO, "lang": "es", "count": max_resultados,
                "from": 0, "output": "xml"},
        timeout=30,
        follow_redirects=True,
    )
    r.raise_for_status()
    articulos = leer_xml(r.content)
    if not articulos and b"<item" in r.content:
        articulos = leer_rss(r.content)

    resultado = []
    for a in articulos:
        if terminos.es_otra_enfermedad(a["title"], a["abstract"]):
            continue
        a["tipo"] = clasificar(a)
        resultado.append(a)
    return resultado


if __name__ == "__main__":
    for a in buscar(10):
        print(a["publication_date"], f"[{a['tipo']}]", a["id_externo"], "-", a["title"])
