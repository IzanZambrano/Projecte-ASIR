# 8. Pruebas

| # | Prueba | Cómo | Resultado esperado | Resultado obtenido | Fecha |
|---|--------|------|--------------------|--------------------|-------|
| 1 | La web responde por HTTPS | `curl -k https://192.168.248.33` | 200 | | |
| 2 | HTTP redirige a HTTPS | `curl -I http://192.168.248.33` | 301 | | |
| 3 | La API conecta con la BD | `curl -k https://192.168.248.33/api/health` | `ok` | | |
| 4 | PostgreSQL no accesible desde fuera | `nc -zv -w3 192.168.248.33 5432` desde el PC de administración | Rechazado o sin respuesta | | |
| 5 | `alpha_app` no puede crear tablas | `CREATE TABLE x(i int);` | Permiso denegado | | |
| 6 | SSH con contraseña rechazado | `ssh -o PubkeyAuthentication=no ...` | Rechazado | | |
| 7 | fail2ban banea | 6 intentos fallidos | IP baneada | | |
| 8 | Escaneo de puertos | `nmap -p- 192.168.248.33` | Solo 22, 80 y 443 (y 9100 desde srv-backup) | | |
| 9 | Copia y restauración | Ver [06-copias.md](06-copias.md) | Datos recuperados | | |
| 10 | Alerta por caída | Parar la API | Aviso en < 3 min | | |
| 11 | Ingesta de PubMed | `python -m app.ingesta.pubmed` | Lista de artículos | | |
| 12 | Ingesta sin duplicados | `python -m app.ingesta.guardar 20` dos veces | 2ª vez: `actualizados: 20` | | |
| 13 | Búsqueda diaria automática | Poner `INGESTA_HORA`/`INGESTA_MINUTO` 2 min más tarde y reiniciar la API | `/ingesta/estado` muestra la ejecución con `estado: ok` | | |
| 14 | Buscador web | Abrir `https://<srv-app>/`, buscar `sarcoglycan`, filtrar por autor y abrir una ficha | Lista de resultados y ficha con enlaces a PubMed y DOI | | |
| 15 | Documentación de la API | Abrir `https://<srv-app>/api/docs` | Swagger carga y permite probar `/papers` | | |
| 16 | La API no recibe la contraseña del administrador | `docker exec alpha-api env \| grep PASSWORD` | Solo aparece la de `alpha_app` | | |
| 17 | Ensayos de ClinicalTrials.gov | `docker exec alpha-api python -m app.ingesta.clinicaltrials` | Lista de ensayos (NCT…) con estado y fase | | |
| 18 | Artículos de SciELO | `docker exec alpha-api python -m app.ingesta.scielo` | Lista de artículos (o error claro si SciELO cambia su formato) | | |
| 19 | Una fuente caída no para las demás | Cortar la salida a una fuente y lanzar `python -m app.ingesta.guardar 20` | Error solo en esa fuente; las demás guardan | | |
| 20 | Pestañas Información / Ensayos | En la web, pulsar «Ensayos y estudios con pacientes» | Solo ensayos; los contadores de las 3 pestañas suman el total | | |
| 21 | Solo sarcoglicanopatías | `python -m app.ingesta.depurar` tras limpiar | `Artículos que no son de sarcoglicanopatías: 0` | | |
| 22 | Filtro por subtipo | `curl -k 'https://192.168.248.33/api/papers?subtipo=beta'` | Solo artículos de beta-sarcoglicano (LGMD2E/R4) | | |
