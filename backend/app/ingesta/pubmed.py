"""Cliente mínimo de las E-utilities de PubMed (NCBI).

Documentación: https://www.ncbi.nlm.nih.gov/books/NBK25501/
Sin API key, NCBI permite 3 peticiones por segundo; con NCBI_API_KEY, 10.

Prueba rápida (sin tocar la base de datos), desde la carpeta backend:

    python -m app.ingesta.pubmed
"""

import os
import time
from xml.etree import ElementTree

import httpx

from app.ingesta import terminos

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"

TERMINO_POR_DEFECTO = terminos.PUBMED

# Tipos de publicación de PubMed que indican un ensayo o un estudio hecho con
# pacientes reales. Todo lo demás (revisiones, estudios de laboratorio,
# modelos animales, guías, casos clínicos...) es "información científica".
# Lista completa: https://pubmed.ncbi.nlm.nih.gov/help/#publication-types
TIPOS_ENSAYO = {
    "Clinical Trial",
    "Clinical Trial, Phase I",
    "Clinical Trial, Phase II",
    "Clinical Trial, Phase III",
    "Clinical Trial, Phase IV",
    "Clinical Trial Protocol",
    "Clinical Trial, Veterinary",  # se descarta abajo: no son personas
    "Controlled Clinical Trial",
    "Randomized Controlled Trial",
    "Pragmatic Clinical Trial",
    "Adaptive Clinical Trial",
    "Equivalence Trial",
    "Clinical Study",
    "Observational Study",
    "Multicenter Study",
}


def clasificar(tipos_publicacion: list[str]) -> str:
    """'ensayo' si PubMed lo marca como ensayo/estudio con pacientes; si no, 'investigacion'."""
    tipos = set(tipos_publicacion) - {"Clinical Trial, Veterinary"}
    return "ensayo" if tipos & TIPOS_ENSAYO else "investigacion"


def _params(**extra):
    params = {"db": "pubmed", "retmode": "json", **extra}
    api_key = os.getenv("NCBI_API_KEY")
    if api_key:
        params["api_key"] = api_key
    return params


def _pausa():
    # Respeta el límite de NCBI entre peticiones seguidas
    time.sleep(0.12 if os.getenv("NCBI_API_KEY") else 0.4)


def buscar_ids(termino: str = TERMINO_POR_DEFECTO, max_resultados: int = 50) -> list[str]:
    """Devuelve los PMID de los artículos más recientes que cumplen el término."""
    # POST: el término de búsqueda es largo y no cabe bien en una URL
    r = httpx.post(
        f"{EUTILS}/esearch.fcgi",
        data=_params(term=termino, retmax=max_resultados, sort="pub_date"),
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["esearchresult"]["idlist"]


def _articulo(pmid: str, doc: dict) -> dict:
    doi = next(
        (i["value"] for i in doc.get("articleids", []) if i["idtype"] == "doi"),
        None,
    )
    return {
        "id_externo": pmid,
        "pmid": pmid,
        "title": doc.get("title"),
        "journal": doc.get("fulljournalname"),
        "publication_date": doc.get("sortpubdate", "")[:10] or None,
        "authors": ", ".join(a["name"] for a in doc.get("authors", [])),
        "doi": doi,
        "url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
        "tipo": clasificar(doc.get("pubtype", [])),
    }


def obtener_resumenes(pmids: list[str], tanda: int = 200) -> list[dict]:
    """Devuelve título, revista, fecha, autores, DOI y tipo (ensayo o no) de cada PMID."""
    articulos = []
    for i in range(0, len(pmids), tanda):
        if i:
            _pausa()
        grupo = pmids[i : i + tanda]
        r = httpx.post(f"{EUTILS}/esummary.fcgi", data=_params(id=",".join(grupo)), timeout=60)
        r.raise_for_status()
        resultado = r.json()["result"]
        for pmid in resultado.get("uids", []):
            articulos.append(_articulo(pmid, resultado[pmid]))
    return articulos


def _texto(nodo) -> str:
    """Texto de un nodo XML incluyendo etiquetas internas (<i>, <sup>...)."""
    return " ".join("".join(nodo.itertext()).split())


def leer_abstracts_xml(xml: bytes) -> dict[str, str]:
    """Extrae {pmid: abstract} de una respuesta de efetch en XML."""
    resumenes: dict[str, str] = {}
    raiz = ElementTree.fromstring(xml)
    for articulo in raiz.iter("PubmedArticle"):
        pmid = articulo.findtext("MedlineCitation/PMID")
        if not pmid:
            continue
        parrafos = []
        for parte in articulo.findall("MedlineCitation/Article/Abstract/AbstractText"):
            texto = _texto(parte)
            if not texto:
                continue
            etiqueta = parte.get("Label")
            parrafos.append(f"{etiqueta.capitalize()}: {texto}" if etiqueta else texto)
        resumenes[pmid] = "\n\n".join(parrafos)
    return resumenes


def obtener_abstracts(pmids: list[str], tanda: int = 200) -> dict[str, str]:
    """Descarga el resumen (abstract) de cada artículo con efetch (XML).

    Devuelve {pmid: abstract}. Si PubMed no tiene resumen para un artículo,
    su valor es "" (así se distingue de "todavía no consultado", que es NULL).
    Los resúmenes estructurados (BACKGROUND, METHODS...) se unen en párrafos.
    """
    resumenes: dict[str, str] = {}
    for i in range(0, len(pmids), tanda):
        if i:
            _pausa()
        grupo = pmids[i : i + tanda]
        r = httpx.post(
            f"{EUTILS}/efetch.fcgi",
            data={**_params(id=",".join(grupo)), "retmode": "xml", "rettype": "abstract"},
            timeout=60,
        )
        r.raise_for_status()
        resumenes.update(leer_abstracts_xml(r.content))
    return resumenes


def buscar(max_resultados: int = 50) -> list[dict]:
    """Artículos más recientes sobre sarcoglicanopatías, con resumen y tipo."""
    pmids = buscar_ids(max_resultados=max_resultados)
    _pausa()
    articulos = obtener_resumenes(pmids)
    _pausa()
    resumenes = obtener_abstracts(pmids)
    for articulo in articulos:
        articulo["abstract"] = resumenes.get(articulo["pmid"])
    return articulos


if __name__ == "__main__":
    for articulo in obtener_resumenes(buscar_ids(max_resultados=10)):
        print(articulo["publication_date"], f"[{articulo['tipo']}]", "-", articulo["title"])
