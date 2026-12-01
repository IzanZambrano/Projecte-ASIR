# Alpha Research

Plataforma inteligente para la búsqueda, recopilación y organización de información científica sobre **deficiencias de sarcoglicanos** y **distrofias musculares de cinturas**.

Proyecto de segundo curso de **ASIR (Administración de Sistemas Informáticos en Red)** que integra administración de sistemas, redes, virtualización, bases de datos y automatización de tareas.

---

## Descripción

Alpha Research tiene como objetivo centralizar publicaciones y estudios científicos, automatizar la búsqueda periódica de nuevas investigaciones y facilitar el acceso a la información mediante filtros, resúmenes y herramientas de consulta.

El repositorio recoge el desarrollo de la aplicación, la configuración de la infraestructura, la documentación técnica y el seguimiento del proyecto.

> **Estado:** la infraestructura (dos servidores) y la aplicación (API, ingesta diaria de PubMed, ClinicalTrials.gov y SciELO con traducción, y web de consulta) están en marcha. Consulta el [Roadmap](#roadmap).

---

## Objetivos

- Centralizar publicaciones y estudios científicos relevantes.
- Automatizar la búsqueda periódica de nuevas investigaciones.
- Permitir filtrar y consultar la información de forma sencilla.
- Generar resúmenes que faciliten la lectura de los documentos.
- Ofrecer una API y una interfaz web para acceder a los datos.

---

## Funcionalidades

- [x] Registro y consulta de publicaciones científicas.
- [x] Búsqueda por texto (título y resumen), autor y fecha.
- [x] Búsqueda automática diaria en las fuentes fiables que recomienda la asociación Proyecto Alpha: PubMed, ClinicalTrials.gov y SciELO (Dialnet y Google Scholar, con la búsqueda preparada). Ver [docs/10](docs/10-fuentes-y-busqueda.md).
- [x] Solo la distrofia de cinturas por déficit de sarcoglicanos (LGMD2C–2F / LGMDR3–R6), con sus nombres antiguos y actuales.
- [x] Pestañas para separar la información de médicos y científicos de los ensayos y estudios con pacientes reales (estado y fase de cada ensayo).
- [x] Filtros por subtipo de sarcoglicano (alfa, beta, gamma, delta) y por fuente.
- [x] Título y resumen traducidos al español y al catalán (LibreTranslate propio).
- [x] API REST para consulta de datos (documentación en `/api/docs`).
- [x] Interfaz web de consulta y filtrado (español, inglés y catalán).
- [ ] Resúmenes automáticos de los estudios (más cortos que el resumen original).

---

## Tecnologías

| Capa | Tecnología |
|------|------------|
| Sistema operativo | Ubuntu Server (servidores) |
| Contenedores | Docker y Docker Compose |
| Backend | Python + FastAPI |
| Base de datos | PostgreSQL |
| Frontend | HTML, CSS y JavaScript sin librerías, servido por Nginx (estilo de Proyecto Alpha: verde #97b238, Roboto y Roboto Slab) |
| Automatización | Ingesta diaria desde PubMed, ClinicalTrials.gov y SciELO |
| Proxy y HTTPS | Nginx |
| Monitorización | Uptime Kuma, Prometheus, Grafana |

---

## Arquitectura

La plataforma se despliega en **dos servidores**, cada uno con su propio Docker Compose:

| Máquina | Servicios |
|---------|-----------|
| **srv-app** | Nginx (HTTPS, web estática), la API FastAPI, el traductor LibreTranslate y PostgreSQL |
| **srv-backup** | Copias de seguridad, Uptime Kuma, Prometheus y Grafana |

Detalles en [docs/02-arquitectura.md](docs/02-arquitectura.md) y [docs/03-red.md](docs/03-red.md).

---

## Estructura del repositorio

```text
Projecte-ASIR/
├── backend/                  # API FastAPI
│   └── app/
│       ├── main.py
│       └── ingesta/          # Búsqueda automática (PubMed, ClinicalTrials.gov, SciELO)
├── frontend/                 # Web estática que sirve Nginx
├── database/
│   ├── schema.sql            # Tablas
│   ├── init/                 # Usuarios y permisos al arrancar
│   └── seed.sql              # Datos de prueba
├── infra/                    # Una carpeta por máquina
│   ├── comun/sistema-base.sh # SSH, ufw, fail2ban, Docker (igual en las 2)
│   ├── srv-app/              # compose.yaml, .env.example, nginx/, postgresql/
│   └── srv-backup/           # compose.yaml, .env.example, prometheus/, grafana/
├── scripts/                  # deploy.sh, backup.sh, restore.sh
├── docs/                     # Documentación del proyecto
└── .github/workflows/ci.yml  # Comprueba que todo se construye
```

El mismo repositorio se clona en las dos máquinas y cada una arranca solo su
carpeta de `infra/`. Cada máquina tiene su `.env.example`; el `.env` real con
las contraseñas solo existe en el servidor y **nunca se sube**.

---

## Instalación

Las guías de [docs/04-instalacion/](docs/04-instalacion/) permiten montar cada
máquina desde cero. Orden recomendado:

1. [Sistema base](docs/04-instalacion/sistema-base.md) — en las dos máquinas.
2. [srv-app](docs/04-instalacion/srv-app.md)
3. [srv-backup](docs/04-instalacion/srv-backup.md)

Resumen, en cada máquina:

```bash
git clone https://github.com/IzanZambrano/Projecte-ASIR.git
cd Projecte-ASIR
sudo ./infra/comun/sistema-base.sh srv-app     # o srv-backup
cp infra/srv-app/.env.example infra/srv-app/.env && nano infra/srv-app/.env
./scripts/deploy.sh srv-app
```

---

## Documentación

| Documento | Contenido |
|-----------|-----------|
| [01 Introducción](docs/01-introduccion.md) | Objetivos y alcance |
| [02 Arquitectura](docs/02-arquitectura.md) | Diagrama y por qué dos máquinas |
| [03 Red](docs/03-red.md) | IPs, puertos y tabla de comunicaciones |
| [04 Instalación](docs/04-instalacion/) | Montaje de cada máquina paso a paso |
| [05 Seguridad](docs/05-seguridad.md) | Medidas aplicadas en cada máquina |
| [06 Copias](docs/06-copias.md) | Plan de copias y prueba de restauración |
| [07 Monitorización](docs/07-monitorizacion.md) | Uptime Kuma, Prometheus y Grafana |
| [08 Pruebas](docs/08-pruebas.md) | Qué se ha probado y resultados |
| [09 Seguimiento](docs/09-seguimiento.md) | Diario, problemas y soluciones |
| [10 Fuentes y búsqueda](docs/10-fuentes-y-busqueda.md) | Fuentes fiables, ensayos frente a información científica y términos exactos de la enfermedad |

---

## Roadmap

Cada fase es un *milestone* en GitHub y cada tarea una *issue* del tablero del proyecto.

1. **Infraestructura** — dos máquinas con sistema base, Docker y red. *(en curso)*
2. **Aplicación** — API, ingesta desde PubMed y web de consulta.
3. **Seguridad** — HTTPS, cortafuegos, permisos de base de datos, pruebas.
4. **Documentación** — guías de instalación, copias, monitorización y memoria.

---

## Contribución

Este es un proyecto académico. Para proponer cambios:

1. Crea una rama con un nombre descriptivo (`feature/nueva-funcionalidad`, `fix/correccion`).
2. Realiza los cambios y añade pruebas cuando sea posible.
3. Abre una *pull request* describiendo la modificación.

---

## Licencia

Pendiente de definir.
