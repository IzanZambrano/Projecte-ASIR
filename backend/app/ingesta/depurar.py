"""Quita de la base de datos los artículos de PubMed que no son de sarcoglicanopatías.

Antes la búsqueda incluía "limb-girdle muscular dystrophy" a secas, que trae
TODOS los tipos de distrofia de cinturas (calpaína, disferlina...). La
asociación pidió que la web devuelva solo la distrofia por déficit de
sarcoglicanos, así que los artículos antiguos que no cumplen la búsqueda nueva
(app/ingesta/terminos.py) sobran.

Uso, desde la carpeta backend (en srv-app: docker compose exec api ...):

    python -m app.ingesta.depurar            # solo muestra qué se borraría
    python -m app.ingesta.depurar --borrar   # los borra de verdad

Antes de borrar, haz una copia: sudo ~/Projecte-ASIR/scripts/backup.sh
"""

import sys

from app.db import conectar
from app.ingesta.pubmed import buscar_ids

SQL_PUBMED = """
SELECT p.id, p.pmid, p.title FROM papers p
JOIN sources s ON s.id = p.source_id
WHERE s.name = 'PubMed' AND p.pmid IS NOT NULL
"""


def sobrantes() -> list[dict]:
    validos = set(buscar_ids(max_resultados=10000))
    if not validos:
        # PubMed no devolvió nada: mejor no borrar todo por un fallo de red
        raise RuntimeError("PubMed no ha devuelto ningún artículo; no se borra nada")
    with conectar() as conn:
        return [f for f in conn.execute(SQL_PUBMED).fetchall() if f["pmid"] not in validos]


def main(borrar: bool) -> None:
    lista = sobrantes()
    print(f"Artículos que no son de sarcoglicanopatías: {len(lista)}")
    for f in lista[:20]:
        print(f"  PMID {f['pmid']}: {f['title'][:100]}")
    if len(lista) > 20:
        print(f"  ... y {len(lista) - 20} más")

    if not lista:
        return
    if not borrar:
        print("\nNo se ha borrado nada. Para borrarlos: python -m app.ingesta.depurar --borrar")
        return
    with conectar() as conn:
        # paper_keywords y paper_traducciones se borran solas (ON DELETE CASCADE)
        conn.execute("DELETE FROM papers WHERE id = ANY(%(ids)s)", {"ids": [f["id"] for f in lista]})
    print(f"Borrados: {len(lista)}")


if __name__ == "__main__":
    main("--borrar" in sys.argv[1:])
