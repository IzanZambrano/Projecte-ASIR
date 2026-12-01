"""Ensayos clínicos de ClinicalTrials.gov (registro oficial de EE. UU., API v2).

Documentación: https://clinicaltrials.gov/data-api/api
No necesita clave. Todo lo que viene de aquí es un ensayo o estudio con
pacientes reales, así que se guarda siempre con tipo = 'ensayo'.

Prueba rápida (sin tocar la base de datos), desde la carpeta backend:

    python -m app.ingesta.clinicaltrials
"""

import httpx

from app.ingesta import terminos

API = "https://clinicaltrials.gov/api/v2/studies"


def _fecha(valor: str | None) -> str | None:
    """ClinicalTrials da "2024-03" o "2024-03-15": PostgreSQL necesita el día."""
    if not valor:
        return None
    return valor if len(valor) == 10 else f"{valor[:7]}-01"


def leer_estudio(estudio: dict) -> dict:
    """Adapta un estudio de la API v2 a las columnas de la tabla papers."""
    p = estudio.get("protocolSection", {})
    ident = p.get("identificationModule", {})
    estado = p.get("statusModule", {})
    diseno = p.get("designModule", {})
    nct = ident["nctId"]

    # Se guardan los códigos de la API (PHASE1, PHASE2...; OBSERVATIONAL si no
    # tiene fase) y la web los traduce a cada idioma.
    fase = "/".join(f for f in diseno.get("phases", []) if f != "NA") or None
    if not fase and diseno.get("studyType") == "OBSERVATIONAL":
        fase = "OBSERVATIONAL"

    responsables = [o.get("name") for o in p.get("contactsLocationsModule", {}).get("overallOfficials", [])]
    condiciones = p.get("conditionsModule", {})

    return {
        "id_externo": nct,
        "pmid": None,
        "title": ident.get("briefTitle") or ident.get("officialTitle"),
        "abstract": p.get("descriptionModule", {}).get("briefSummary"),
        "authors": ", ".join(r for r in responsables if r) or None,
        "journal": None,
        # Fecha de inicio del ensayo; si no la hay, la de registro
        "publication_date": _fecha(estado.get("startDateStruct", {}).get("date")
                                   or estado.get("studyFirstPostDateStruct", {}).get("date")),
        "doi": None,
        "url": f"https://clinicaltrials.gov/study/{nct}",
        "tipo": "ensayo",
        "estado_ensayo": estado.get("overallStatus"),   # RECRUITING, COMPLETED...
        "fase": fase,
        "patrocinador": p.get("sponsorCollaboratorsModule", {}).get("leadSponsor", {}).get("name"),
        "keywords": condiciones.get("keywords", []),
        "_condiciones": condiciones.get("conditions", []),
    }


def buscar(max_resultados: int = 100) -> list[dict]:
    """Ensayos sobre sarcoglicanopatías (hay pocos: se descargan todos cada día)."""
    estudios: list[dict] = []
    token = None
    while len(estudios) < max_resultados:
        params = {
            "query.term": terminos.CLINICALTRIALS,
            "pageSize": min(100, max_resultados - len(estudios)),
            "format": "json",
        }
        if token:
            params["pageToken"] = token
        r = httpx.get(API, params=params, timeout=30, headers={"Accept": "application/json"})
        r.raise_for_status()
        datos = r.json()
        estudios.extend(datos.get("studies", []))
        token = datos.get("nextPageToken")
        if not token:
            break

    ensayos = []
    for estudio in estudios:
        ensayo = leer_estudio(estudio)
        if terminos.es_otra_enfermedad(ensayo["title"], " ".join(ensayo.pop("_condiciones"))):
            continue
        ensayos.append(ensayo)
    return ensayos


if __name__ == "__main__":
    for e in buscar(10):
        print(e["id_externo"], e["estado_ensayo"], e["fase"], "-", e["title"])
