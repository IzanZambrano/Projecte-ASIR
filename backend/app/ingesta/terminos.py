"""Qué enfermedad buscamos exactamente y con qué términos.

Indicación de la asociación Proyecto Alpha: la plataforma tiene que devolver
información sobre la DISTROFIA MUSCULAR DE CINTURAS POR DÉFICIT DE
SARCOGLICANOS (sarcoglicanopatías), no sobre todas las distrofias de cinturas.
Hay muchos otros tipos de LGMD (calpaína, disferlina, anoctamina...) que NO
deben aparecer.

Cada subtipo tiene una nomenclatura antigua y una actual:

    Alfa  (gen SGCA): LGMD2D / LGMDR3
    Beta  (gen SGCB): LGMD2E / LGMDR4
    Gamma (gen SGCG): LGMD2C / LGMDR5
    Delta (gen SGCD): LGMD2F / LGMDR6

Términos generales: sarcoglycan deficiency, sarcoglycan-related muscular
dystrophy, limb-girdle muscular dystrophy (LGMD) — este último SOLO si va
acompañado de "sarcoglycan", porque por sí solo incluye los otros tipos.

Todo lo que busca la ingesta sale de aquí: si la asociación pide añadir o
quitar un término, se cambia solo en este archivo.
"""

# Subtipos: nombre, gen, nomenclatura antigua y actual, y las formas en que
# aparecen escritos en los artículos (para el filtro "subtipo" de la API).
SUBTIPOS = {
    "alfa": {
        "gen": "SGCA", "antigua": "LGMD2D", "actual": "LGMDR3",
        "textos": ["alpha-sarcoglycan", "alpha sarcoglycan", "α-sarcoglycan", "α sarcoglycan",
                   "alfa-sarcoglicano", "alfa sarcoglicano", "α-sarcoglicano", "adhalin",
                   "SGCA", "LGMD2D", "LGMD 2D", "LGMD-2D", "LGMDR3", "LGMD R3", "LGMD-R3"],
    },
    "beta": {
        "gen": "SGCB", "antigua": "LGMD2E", "actual": "LGMDR4",
        "textos": ["beta-sarcoglycan", "beta sarcoglycan", "β-sarcoglycan", "β sarcoglycan",
                   "beta-sarcoglicano", "beta sarcoglicano", "β-sarcoglicano",
                   "SGCB", "LGMD2E", "LGMD 2E", "LGMD-2E", "LGMDR4", "LGMD R4", "LGMD-R4"],
    },
    "gamma": {
        "gen": "SGCG", "antigua": "LGMD2C", "actual": "LGMDR5",
        "textos": ["gamma-sarcoglycan", "gamma sarcoglycan", "γ-sarcoglycan", "γ sarcoglycan",
                   "gamma-sarcoglicano", "gamma sarcoglicano", "γ-sarcoglicano",
                   "SGCG", "LGMD2C", "LGMD 2C", "LGMD-2C", "LGMDR5", "LGMD R5", "LGMD-R5"],
    },
    "delta": {
        "gen": "SGCD", "antigua": "LGMD2F", "actual": "LGMDR6",
        "textos": ["delta-sarcoglycan", "delta sarcoglycan", "δ-sarcoglycan", "δ sarcoglycan",
                   "delta-sarcoglicano", "delta sarcoglicano", "δ-sarcoglicano",
                   "SGCD", "LGMD2F", "LGMD 2F", "LGMD-2F", "LGMDR6", "LGMD R6", "LGMD-R6"],
    },
}

_CODIGOS = [c for s in SUBTIPOS.values() for c in (s["antigua"], s["actual"])]
_CODIGOS_SEPARADOS = [f"{c[:4]} {c[4:]}" for c in _CODIGOS]   # "LGMD 2D", "LGMD R3"

# --- PubMed (sintaxis de búsqueda de PubMed) ---------------------------------
# sarcoglycan* sola no basta: encontraría artículos de Duchenne que solo
# mencionan los sarcoglicanos de pasada, y el épsilon-sarcoglicano (SGCE), que
# causa una distonía y no una distrofia muscular. Por eso "sarcoglycan" tiene
# que estar en el TÍTULO ([ti]) y acompañado de "muscular dystrophy",
# "limb-girdle", "LGMD" o "muscle".
PUBMED = (
    "("
    '"Sarcoglycanopathies"[MeSH] '
    "OR sarcoglycanopath*[tiab] "
    'OR "sarcoglycan deficiency"[tiab] OR "sarcoglycan deficient"[tiab] '
    'OR "sarcoglycan-related"[tiab] '
    + "".join(f"OR {c}[tiab] " for c in _CODIGOS)
    + "".join(f'OR "{c}"[tiab] ' for c in _CODIGOS_SEPARADOS)
    + "OR (sarcoglycan*[ti] AND ("
    '"muscular dystrophy"[tiab] OR "muscular dystrophies"[tiab] OR limb-girdle[tiab] '
    'OR LGMD[tiab] OR "Muscular Dystrophies, Limb-Girdle"[MeSH] OR muscle[tiab]))'
    ")"
)

# --- ClinicalTrials.gov (sintaxis "Essie" de la API v2) ----------------------
CLINICALTRIALS = (
    "(sarcoglycan OR sarcoglycanopathy OR sarcoglycanopathies "
    'OR "sarcoglycan deficiency" OR "sarcoglycan-deficient" '
    + " ".join(f"OR {c}" for c in _CODIGOS)
    + " "
    + " ".join(f'OR "{c}"' for c in _CODIGOS_SEPARADOS)
    + ")"
)

# --- SciELO (buscador iAHx de search.scielo.org) -----------------------------
# Incluye los términos en castellano y portugués (sarcoglicano/sarcoglicana).
SCIELO = (
    "sarcoglycan OR sarcoglycans OR sarcoglycanopathy OR sarcoglycanopathies "
    "OR sarcoglicano OR sarcoglicanos OR sarcoglicanopatia OR sarcoglicanopatias "
    "OR sarcoglicanopatía OR sarcoglicanopatías OR sarcoglicana OR sarcoglicanas "
    + " ".join(f"OR {c}" for c in _CODIGOS)
)

# Palabras que delatan que un resultado habla del épsilon-sarcoglicano (SGCE,
# distonía mioclónica) y no de la distrofia: se descartan.
EXCLUIR = ("dystonia", "distonía", "distonia", "epsilon-sarcoglycan", "ε-sarcoglycan", "SGCE")


def es_otra_enfermedad(*textos: str | None) -> bool:
    """True si el texto habla de distonía/épsilon-sarcoglicano y no de LGMD."""
    texto = " ".join(t for t in textos if t).lower()
    if not any(p.lower() in texto for p in EXCLUIR):
        return False
    # Si además nombra la distrofia, se queda (puede comparar ambas)
    return not any(p in texto for p in ("muscular dystrophy", "distrofia muscular", "lgmd"))


# --- Fuentes sin API: la web enlaza a ellas con la búsqueda preparada --------
# Dialnet y Google Scholar no ofrecen una API pública y sus condiciones de uso
# no permiten descargar resultados de forma automática.
BUSQUEDA_DIALNET = "sarcoglicanos OR sarcoglicanopatía OR sarcoglycan OR LGMDR3 OR LGMDR4 OR LGMDR5 OR LGMDR6"
BUSQUEDA_SCHOLAR = (
    '"sarcoglycan deficiency" OR sarcoglycanopathy OR "sarcoglycan-related muscular dystrophy" '
    "OR LGMD2D OR LGMD2E OR LGMD2C OR LGMD2F OR LGMDR3 OR LGMDR4 OR LGMDR5 OR LGMDR6"
)


if __name__ == "__main__":
    for nombre in ("PUBMED", "CLINICALTRIALS", "SCIELO"):
        print(f"--- {nombre}\n{globals()[nombre]}\n")
