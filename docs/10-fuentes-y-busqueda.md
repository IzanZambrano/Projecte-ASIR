# 10. Fuentes de información y criterios de búsqueda

Cambios pedidos por la asociación **Proyecto Alpha** (diciembre de 2026). Ellos
son los expertos en la enfermedad: estos criterios salen de su experiencia.

## 1. Fuentes fiables

Toda la información de Alpha Research tiene que salir de estas fuentes, y solo
de ellas:

| Fuente | Contenido | ¿Cómo la usa Alpha Research? |
|--------|-----------|------------------------------|
| [PubMed](https://pubmed.ncbi.nlm.nih.gov/) | Medicina, enfermería, genética, biomedicina y ciencias de la salud | Descarga automática diaria (API E-utilities) — `app/ingesta/pubmed.py` |
| [ClinicalTrials.gov](https://clinicaltrials.gov/) | Registro de ensayos clínicos, tratamientos experimentales y estudios de investigación clínica | Descarga automática diaria (API v2) — `app/ingesta/clinicaltrials.py` |
| [SciELO](https://scielo.org/) | Ciencias de la salud, psicología, educación y ciencias sociales; acceso abierto | Descarga automática diaria (buscador iAHx en XML) — `app/ingesta/scielo.py` |
| [Dialnet](https://dialnet.unirioja.es/) | Psicología, educación, ciencias sociales y humanidades; sobre todo en castellano | **Enlace con la búsqueda preparada** (sin API pública) |
| [Google Scholar](https://scholar.google.es/) | Artículos, tesis y publicaciones de todas las disciplinas | **Enlace con la búsqueda preparada** (sin API; sus condiciones prohíben la descarga automática) |

Dialnet y Google Scholar no ofrecen una API y bloquean (o prohíben) los robots
que leen sus páginas de resultados. Programar un "scraper" sería frágil y
saltarse sus condiciones de uso, así que la web muestra un botón que abre esa
fuente con la búsqueda de la enfermedad ya escrita (`GET /api/fuentes`).

Cada fuente se descarga por separado: si una falla (web caída, cambio de
formato), las demás se guardan igualmente y el error queda en
`/api/ingesta/estado`. Las fuentes activas se eligen en el `.env`:

```
INGESTA_FUENTES=pubmed,clinicaltrials,scielo
```

Si un mismo artículo llega por dos fuentes (mismo DOI), se guarda una sola vez
y el segundo se cuenta como `repetidos`.

## 2. Información científica frente a ensayos con pacientes

La web tiene tres pestañas encima de los resultados:

| Pestaña | Qué incluye | Valor de `tipo` |
|---------|-------------|-----------------|
| Todo | Todo lo recopilado | — |
| Información de médicos y científicos | Revisiones, estudios de laboratorio, genética, modelos animales, casos clínicos, guías | `investigacion` |
| Ensayos y estudios con pacientes | Ensayos clínicos, tratamientos experimentales y estudios hechos con pacientes reales (salgan bien o mal) | `ensayo` |

Cómo se decide el tipo de cada registro:

- **ClinicalTrials.gov:** todo es `ensayo`. Además se guarda el estado
  (buscando participantes, finalizado, interrumpido...), la fase y el promotor.
- **PubMed:** según el *tipo de publicación* que asigna la propia National
  Library of Medicine. Es `ensayo` si tiene alguno de: *Clinical Trial* (y sus
  fases I–IV), *Randomized Controlled Trial*, *Controlled Clinical Trial*,
  *Clinical Study*, *Observational Study*, *Multicenter Study*, *Clinical Trial
  Protocol*, etc. (lista en `TIPOS_ENSAYO` de `pubmed.py`). Lo demás es
  `investigacion`. Los artículos muy recientes pueden tardar unas semanas en
  recibir su tipo en PubMed; la ingesta diaria los actualiza.
- **SciELO:** no clasifica sus artículos, así que se buscan expresiones como
  *clinical trial*, *ensayo clínico*, *randomized*, *fase II*... en el título y
  el resumen.

En la API: `GET /api/papers?tipo=ensayo` (o `investigacion`). La respuesta
incluye `por_tipo`, con cuántos hay de cada tipo para los filtros elegidos.

## 3. La enfermedad exacta

La plataforma tiene que devolver la **distrofia muscular de cinturas por
déficit de sarcoglicanos** (sarcoglicanopatías) y no los demás tipos de
distrofia de cinturas (calpaína, disferlina, anoctamina...).

| Subtipo | Gen | Nomenclatura antigua | Nomenclatura actual |
|---------|-----|----------------------|---------------------|
| Alfa | SGCA | LGMD2D | LGMDR3 |
| Beta | SGCB | LGMD2E | LGMDR4 |
| Gamma | SGCG | LGMD2C | LGMDR5 |
| Delta | SGCD | LGMD2F | LGMDR6 |

Términos generales: *sarcoglycan deficiency* (deficiencia de sarcoglicanos),
*sarcoglycan-related muscular dystrophy* (distrofia muscular relacionada con
los sarcoglicanos) y *limb-girdle muscular dystrophy, LGMD* (distrofia muscular
de cinturas).

Todos los términos están en un único archivo,
[`backend/app/ingesta/terminos.py`](../backend/app/ingesta/terminos.py). Para
verlos tal como se envían a cada fuente:

```bash
docker exec alpha-api python -m app.ingesta.terminos
```

Decisiones:

- *limb-girdle muscular dystrophy* **solo cuenta si va con "sarcoglycan"**:
  por sí solo trae todos los tipos de LGMD, que es justo lo que la asociación
  pidió evitar.
- En PubMed, "sarcoglycan" tiene que estar en el **título** y acompañado de
  *muscular dystrophy*, *limb-girdle*, *LGMD* o *muscle*. Así no entran los
  artículos de Duchenne que solo citan los sarcoglicanos de pasada.
- Se descartan los resultados sobre el **épsilon-sarcoglicano** (gen SGCE),
  que causa una distonía mioclónica y no una distrofia muscular.
- Las dos nomenclaturas se buscan también con espacio (`LGMD R3`, `LGMD 2D`).

La web tiene un filtro **Sarcoglicano** (alfa, beta, gamma, delta) que busca
en el título y el resumen cualquiera de las formas de escribir cada subtipo
(`GET /api/papers?subtipo=gamma`).

## 4. Limpieza de los artículos antiguos

La búsqueda anterior incluía *limb-girdle muscular dystrophy* a secas, así que
la base de datos tiene artículos de otros tipos de LGMD. Para quitarlos (en
srv-app, después de hacer una copia):

```bash
sudo ~/Projecte-ASIR/scripts/backup.sh
docker exec alpha-api python -m app.ingesta.depurar            # muestra cuáles sobran
docker exec alpha-api python -m app.ingesta.depurar --borrar   # los borra
```
