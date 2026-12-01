"""Fuentes fiables de información: /fuentes."""

from urllib.parse import quote_plus

from fastapi import APIRouter

from app.db import conectar
from app.ingesta.terminos import BUSQUEDA_DIALNET, BUSQUEDA_SCHOLAR, SUBTIPOS

router = APIRouter(prefix="/fuentes", tags=["fuentes"])

# Fuentes recomendadas por la asociación Proyecto Alpha.
# automatica = se descarga cada día; si no, la web enlaza con la búsqueda preparada.
FUENTES = [
    {"nombre": "PubMed", "url": "https://pubmed.ncbi.nlm.nih.gov/", "automatica": True,
     "busqueda": None},
    {"nombre": "ClinicalTrials.gov", "url": "https://clinicaltrials.gov/", "automatica": True,
     "busqueda": None},
    {"nombre": "SciELO", "url": "https://scielo.org/", "automatica": True,
     "busqueda": None},
    {"nombre": "Dialnet", "url": "https://dialnet.unirioja.es/", "automatica": False,
     "busqueda": "https://dialnet.unirioja.es/buscar/documentos?querysDismax.DOCUMENTAL_TODO="
                 + quote_plus(BUSQUEDA_DIALNET)},
    {"nombre": "Google Scholar", "url": "https://scholar.google.es/", "automatica": False,
     "busqueda": "https://scholar.google.es/scholar?hl=es&q=" + quote_plus(BUSQUEDA_SCHOLAR)},
]


@router.get("")
def listar_fuentes():
    """Fuentes fiables, cuántos registros hay de cada una y la búsqueda preparada
    para las que no se descargan automáticamente. Incluye los subtipos de la
    enfermedad con su nomenclatura antigua y actual."""
    with conectar() as conn:
        cuentas = {
            f["name"]: f["n"]
            for f in conn.execute(
                "SELECT s.name, count(p.id) AS n FROM sources s "
                "LEFT JOIN papers p ON p.source_id = s.id GROUP BY s.name"
            )
        }
    return {
        "fuentes": [{**f, "registros": cuentas.get(f["nombre"], 0)} for f in FUENTES],
        "subtipos": {
            nombre: {k: v for k, v in datos.items() if k != "textos"}
            for nombre, datos in SUBTIPOS.items()
        },
    }
