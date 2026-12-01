# 1. Introducción

## Contexto

Las deficiencias de sarcoglicanos son un grupo de distrofias musculares de
cinturas (LGMD) poco frecuentes: alfa (LGMD2D/LGMDR3), beta (LGMD2E/LGMDR4),
gamma (LGMD2C/LGMDR5) y delta (LGMD2F/LGMDR6). La investigación está dispersa
en muchas revistas y registros de ensayos, y es difícil seguirla al día.

## Objetivos

1. Recopilar automáticamente publicaciones científicas y ensayos clínicos sobre
   el tema de las fuentes fiables que recomienda la asociación Proyecto Alpha
   (PubMed, ClinicalTrials.gov, SciELO, Dialnet y Google Scholar; ver
   [10-fuentes-y-busqueda.md](10-fuentes-y-busqueda.md)).
2. Almacenarlas en una base de datos consultable.
3. Ofrecer una API y una web para buscar y filtrar.
4. Desplegarlo en una infraestructura de **dos servidores** (aplicación y
   copias/monitorización) segura,
   monitorizada y con copias de seguridad probadas.

## Alcance

| Incluido | Fuera de alcance |
|----------|------------------|
| Ingesta diaria desde PubMed, ClinicalTrials.gov y SciELO | Descarga automática de Dialnet y Google Scholar (no tienen API) |
| Separación información científica / ensayos con pacientes | Otros tipos de distrofia de cinturas |
| API REST de consulta | Gestión de usuarios con roles |
| Web de búsqueda | Alta disponibilidad / clúster |
| HTTPS, cortafuegos, fail2ban | Despliegue en la nube |
| Copias automáticas y restauración | |
| Monitorización y alertas | |

## Equipo y reparto

| Persona | Responsabilidades |
|---------|-------------------|
| _Nombre_ | _p. ej. srv-app, Nginx, API, frontend_ |
| _Nombre_ | _p. ej. srv-backup, copias, monitorización_ |
