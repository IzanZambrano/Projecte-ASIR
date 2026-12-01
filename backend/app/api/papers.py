"""Buscador de publicaciones: /papers y /papers/{id}."""

from datetime import date
from typing import Literal

from fastapi import APIRouter, HTTPException, Query

from app.db import conectar
from app.ingesta.terminos import SUBTIPOS

router = APIRouter(prefix="/papers", tags=["papers"])

# El título sale en el idioma pedido si hay traducción; si no, el original (inglés).
COLUMNAS = """
    p.id, p.pmid, COALESCE(t.title, p.title) AS title, p.title AS title_original,
    (t.paper_id IS NOT NULL) AS traducido,
    p.authors, p.journal, p.publication_date, p.doi, p.url, s.name AS source,
    p.id_externo, COALESCE(p.tipo, 'investigacion') AS tipo,
    p.estado_ensayo, p.fase, p.patrocinador
"""

DESDE = """
    FROM papers p
    LEFT JOIN sources s ON s.id = p.source_id
    LEFT JOIN paper_traducciones t ON t.paper_id = p.id AND t.idioma = %(lang)s
"""

Idioma = Literal["es", "en", "ca"]
DESCRIPCION_LANG = "Idioma del título y el resumen (traducción automática; en = original)"

Tipo = Literal["investigacion", "ensayo"]
DESCRIPCION_TIPO = (
    "investigacion = información de médicos y científicos (revisiones, laboratorio, "
    "modelos animales...); ensayo = ensayos clínicos y estudios con pacientes reales"
)
Subtipo = Literal["alfa", "beta", "gamma", "delta"]
DESCRIPCION_SUBTIPO = (
    "Sarcoglicano afectado: alfa (LGMD2D/LGMDR3), beta (LGMD2E/LGMDR4), "
    "gamma (LGMD2C/LGMDR5) o delta (LGMD2F/LGMDR6)"
)


@router.get("")
def buscar_papers(
    q: str | None = Query(None, description="Texto a buscar en el título o el resumen (original o traducido)"),
    autor: str | None = Query(None, description="Parte del nombre de un autor"),
    desde: date | None = Query(None, description="Publicados desde (AAAA-MM-DD)"),
    hasta: date | None = Query(None, description="Publicados hasta (AAAA-MM-DD)"),
    tipo: Tipo | None = Query(None, description=DESCRIPCION_TIPO),
    fuente: str | None = Query(None, description="Nombre de la fuente: PubMed, ClinicalTrials.gov o SciELO"),
    subtipo: Subtipo | None = Query(None, description=DESCRIPCION_SUBTIPO),
    pagina: int = Query(1, ge=1),
    por_pagina: int = Query(20, ge=1, le=100),
    lang: Idioma = Query("en", description=DESCRIPCION_LANG),
):
    """Lista las publicaciones, de la más reciente a la más antigua.

    Además del total, devuelve cuántas hay de cada tipo (por_tipo) con los
    mismos filtros, para las pestañas Información / Ensayos de la web.
    """
    condiciones = []
    params: dict = {"lang": lang}

    if q:
        # Se busca en el original y en cualquier traducción: "terapia génica" también encuentra
        condiciones.append("""(
            p.title ILIKE %(q)s OR p.abstract ILIKE %(q)s
            OR EXISTS (SELECT 1 FROM paper_traducciones tq
                       WHERE tq.paper_id = p.id AND (tq.title ILIKE %(q)s OR tq.abstract ILIKE %(q)s))
        )""")
        params["q"] = f"%{q}%"
    if autor:
        condiciones.append("p.authors ILIKE %(autor)s")
        params["autor"] = f"%{autor}%"
    if desde:
        condiciones.append("p.publication_date >= %(desde)s")
        params["desde"] = desde
    if hasta:
        condiciones.append("p.publication_date <= %(hasta)s")
        params["hasta"] = hasta
    if fuente:
        condiciones.append("p.source_id = (SELECT id FROM sources WHERE name = %(fuente)s)")
        params["fuente"] = fuente
    if subtipo:
        condiciones.append("(p.title ILIKE ANY(%(sub)s) OR p.abstract ILIKE ANY(%(sub)s))")
        params["sub"] = [f"%{texto}%" for texto in SUBTIPOS[subtipo]["textos"]]

    # Los recuentos por tipo usan todos los filtros menos el propio tipo
    where_sin_tipo = ("WHERE " + " AND ".join(condiciones)) if condiciones else ""
    if tipo:
        # Los artículos aún sin clasificar (NULL) cuentan como información
        condiciones.append("COALESCE(p.tipo, 'investigacion') = %(tipo)s")
        params["tipo"] = tipo
    where = ("WHERE " + " AND ".join(condiciones)) if condiciones else ""
    params["limite"] = por_pagina
    params["offset"] = (pagina - 1) * por_pagina

    with conectar() as conn:
        total = conn.execute(
            f"SELECT count(*) AS n FROM papers p {where}", params
        ).fetchone()["n"]
        resultados = conn.execute(
            f"""
            SELECT {COLUMNAS}
            {DESDE}
            {where}
            ORDER BY p.publication_date DESC NULLS LAST, p.id DESC
            LIMIT %(limite)s OFFSET %(offset)s
            """,
            params,
        ).fetchall()
        por_tipo = {"investigacion": 0, "ensayo": 0}
        for fila in conn.execute(
            f"""SELECT COALESCE(p.tipo, 'investigacion') AS tipo, count(*) AS n
                FROM papers p {where_sin_tipo} GROUP BY 1""",
            params,
        ):
            por_tipo[fila["tipo"]] = fila["n"]

    return {
        "total": total,
        "por_tipo": por_tipo,
        "pagina": pagina,
        "por_pagina": por_pagina,
        "resultados": resultados,
    }


@router.get("/{paper_id}")
def ver_paper(paper_id: int, lang: Idioma = Query("en", description=DESCRIPCION_LANG)):
    """Devuelve una publicación con su resumen y sus palabras clave."""
    with conectar() as conn:
        paper = conn.execute(
            f"""
            SELECT {COLUMNAS},
                   COALESCE(t.abstract, p.abstract) AS abstract, p.abstract AS abstract_original,
                   p.summary, p.created_at, p.updated_at
            {DESDE}
            WHERE p.id = %(id)s
            """,
            {"id": paper_id, "lang": lang},
        ).fetchone()
        if paper is None:
            raise HTTPException(status_code=404, detail="Publicación no encontrada")

        paper["keywords"] = [
            fila["keyword"]
            for fila in conn.execute(
                "SELECT keyword FROM paper_keywords WHERE paper_id = %(id)s ORDER BY keyword",
                {"id": paper_id},
            )
        ]
    return paper
