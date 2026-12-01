// Alpha Research — traducciones (español, inglés y catalán) y selector de idioma.
// Los textos fijos de index.html llevan data-i18n="clave"; los de app.js usan t("clave").
// El idioma elegido se guarda en el navegador (localStorage).
"use strict";

(() => { // todo dentro de una función: solo se publica window.I18N

const IDIOMAS = {
  es: { nombre: "Español", locale: "es-ES", bandera: "img/banderas/es.svg" },
  en: { nombre: "English", locale: "en-GB", bandera: "img/banderas/en.svg" },
  ca: { nombre: "Català", locale: "ca-ES", bandera: "img/banderas/ca.svg" },
};

const TEXTOS = {
  es: {
    "doc.titulo": "Alpha Research · Publicaciones sobre sarcoglicanopatías",
    "doc.descripcion": "Buscador de publicaciones científicas y ensayos clínicos sobre distrofia muscular de cinturas por déficit de sarcoglicanos, actualizado cada día desde fuentes fiables.",
    "saltar": "Saltar a las publicaciones",
    "marca.inicio": "Alpha Research, inicio",
    "marca.lema": "Investigación en sarcoglicanopatías",
    "menu.etiqueta": "Principal",
    "menu.publicaciones": "Publicaciones",
    "menu.como": "Cómo funciona",
    "menu.api": "API",
    "menu.colabora": "Colabora ↗",
    "idioma.boton": "Cambiar idioma",
    "portada.antetitulo": "Distrofia muscular de cinturas · LGMD R3–R6",
    "portada.titular": "Toda la investigación sobre sarcoglicanopatías, <em>en un solo lugar.</em>",
    "portada.entradilla": "Cada día recopilamos las nuevas publicaciones científicas y los ensayos clínicos de fuentes fiables (PubMed, ClinicalTrials.gov y SciELO) para que pacientes, familias e investigadores los encuentren de forma sencilla.",
    "buscador.etiqueta": "Buscar publicaciones",
    "buscador.q": "Buscar en títulos y resúmenes",
    "buscador.q.ph": "Busca por tema: sarcoglycan, gene therapy, variant…",
    "buscador.buscar": "Buscar",
    "buscador.autor": "Autor",
    "buscador.autor.ph": "Apellido del autor",
    "buscador.desde": "Publicado desde",
    "buscador.hasta": "Hasta",
    "buscador.limpiar": "Limpiar",
    "buscador.frecuentes": "Búsquedas frecuentes:",
    "cifras.total": "publicaciones recopiladas",
    "cifras.cadaDia": "Cada día",
    "cifras.auto": "actualización automática",
    "cifras.fuente": "recomendadas por Proyecto Alpha",
    "cifras.ultima": "última actualización automática",
    "cifras.cadaDiaHora": "Cada día, {hora} h",
    "pub.titulo": "Publicaciones",
    "pub.paginas": "Páginas de resultados",
    "como.titulo": "Cómo funciona",
    "como.1.t": "Búsqueda diaria",
    "como.1.p": "Cada mañana el sistema consulta PubMed, ClinicalTrials.gov y SciELO y recoge lo más reciente sobre la distrofia de cinturas por déficit de sarcoglicanos (LGMD R3–R6), y nada más.",
    "como.2.t": "Base de datos propia",
    "como.2.p": "Los artículos se guardan en nuestro servidor PostgreSQL, sin duplicados y con copia de seguridad diaria.",
    "como.3.t": "Consulta abierta",
    "como.3.p": "Cualquiera puede buscar por tema, subtipo, fuente, autor o fecha, separar la información científica de los ensayos con pacientes y abrir el original.",
    "colabora.titulo": "Caminamos con la esperanza de encontrar una cura.",
    "colabora.texto": "La asociación Proyecto Alpha apoya a las personas afectadas y a sus familias e impulsa la investigación de estas enfermedades.",
    "colabora.boton": "Colabora con Proyecto Alpha ↗",
    "pie.texto": "Buscador de publicaciones científicas sobre sarcoglicanopatías. Proyecto del ciclo de Administración de Sistemas Informáticos en Red (ASIX).",
    "pie.aviso": "La información de esta web no sustituye la opinión de un profesional sanitario.",
    "pie.explorar": "Explorar",
    "pie.docs": "Documentación de la API",
    "pie.enlaces": "Enlaces",
    "pie.asociacion": "Asociación Proyecto Alpha ↗",
    "estado.comprobando": "Comprobando el servicio…",
    "estado.ok": "Servicio en funcionamiento",
    "estado.sinBD": "Base de datos no disponible",
    "estado.caido": "Servicio no disponible",
    "ingesta.ultima": "Última búsqueda: {fecha} ({nuevos} nuevas)",
    "ingesta.fallo": "La última búsqueda falló ({fecha})",
    "ingesta.proxima": "Próxima: {cuando}",
    "fecha.sin": "Sin fecha",
    "fecha.sf": "s/f",
    "fecha.hoy": "hoy a las {hora}",
    "fecha.manana": "mañana a las {hora}",
    "fecha.ayer": "ayer a las {hora}",
    "fecha.dia": "{dia} a las {hora}",
    "autores.no": "Autores no disponibles",
    "autores.mas": "{lista} y {n} más",
    "buscando": "Buscando…",
    "error.cargar": "No se han podido cargar las publicaciones",
    "error.cargar.p": "Comprueba tu conexión o vuelve a intentarlo en unos minutos.",
    "tarjeta.publicado": "Publicado el {fecha}.",
    "tarjeta.ver": "Ver ficha →",
    "res.ninguno": "No hay resultados",
    "res.ninguno.p": "Prueba con otras palabras, en inglés, o quita algún filtro.",
    "res.vacio": "Todavía no hay publicaciones",
    "res.vacio.p": "La búsqueda diaria en las fuentes las irá añadiendo automáticamente.",
    "res.para": " para «{q}»",
    "res.rango": "{desde}–{hasta} de {total} resultados{busqueda} · más recientes primero",
    "res.uno": "{total} resultado{busqueda} · más recientes primero",
    "res.varios": "{total} resultados{busqueda} · más recientes primero",
    "pag.anterior": "Página anterior",
    "pag.siguiente": "Página siguiente",
    "pag.n": "Página {n}",
    "ficha.cargando": "Cargando…",
    "ficha.cerrar": "Cerrar",
    "ficha.autores": "Autores",
    "ficha.autores.no": "No disponibles",
    "ficha.revista": "Revista",
    "ficha.publicado": "Publicado",
    "ficha.fuente": "Fuente",
    "ficha.anadido": "Añadido",
    "ficha.resumen": "Resumen",
    "ficha.abstract": "Resumen",
    "trad.aviso": "Título y resumen traducidos automáticamente.",
    "trad.verOriginal": "Ver original",
    "trad.verTraduccion": "Ver traducción",
    "ficha.sinResumen": "El resumen completo está disponible en {fuente}.",
    "ficha.claves": "Palabras clave",
    "ficha.doi": "Texto completo ↗",
    "ficha.cita": "Copiar cita",
    "ficha.citaOk": "Cita copiada al portapapeles",
    "ficha.noEncontrada": "Publicación no encontrada",
    "ficha.noEncontrada.p": "Puede que el enlace sea incorrecto.",
    "ficha.error": "No se ha podido cargar",
    "ficha.error.p": "Vuelve a intentarlo en unos minutos.",
    "cita.sf": "s. f.",
    "menu.enfermedad": "La enfermedad",
    "menu.fuentes": "Fuentes",
    "buscador.subtipo": "Sarcoglicano",
    "buscador.subtipo.todos": "Todos",
    "subtipo.alfa.op": "Alfa · LGMD2D / LGMDR3",
    "subtipo.beta.op": "Beta · LGMD2E / LGMDR4",
    "subtipo.gamma.op": "Gamma · LGMD2C / LGMDR5",
    "subtipo.delta.op": "Delta · LGMD2F / LGMDR6",
    "buscador.fuente": "Fuente",
    "buscador.fuente.todas": "Todas",
    "cifras.fuentes": "5 fuentes fiables",
    "cifras.autoFuentes": "actualización automática de las fuentes",
    "pestanas.etiqueta": "Tipo de información",
    "pestanas.todo": "Todo",
    "pestanas.investigacion": "Información de médicos y científicos",
    "pestanas.ensayo": "Ensayos y estudios con pacientes",
    "pestanas.explica.todo": "Toda la información recopilada: artículos de médicos y científicos y ensayos con pacientes.",
    "pestanas.explica.investigacion": "Artículos de médicos y científicos: revisiones, estudios de laboratorio, genética, modelos animales y casos clínicos.",
    "pestanas.explica.ensayo": "Ensayos clínicos, tratamientos experimentales y estudios hechos con pacientes reales, salgan bien o mal.",
    "tipo.investigacion": "Información científica",
    "tipo.ensayo": "Ensayo con pacientes",
    "ensayo.estado.RECRUITING": "Buscando participantes",
    "ensayo.estado.NOT_YET_RECRUITING": "Aún no busca participantes",
    "ensayo.estado.ENROLLING_BY_INVITATION": "Participación por invitación",
    "ensayo.estado.ACTIVE_NOT_RECRUITING": "En curso, sin nuevos participantes",
    "ensayo.estado.COMPLETED": "Finalizado",
    "ensayo.estado.SUSPENDED": "Suspendido",
    "ensayo.estado.TERMINATED": "Interrumpido",
    "ensayo.estado.WITHDRAWN": "Retirado",
    "ensayo.estado.UNKNOWN": "Estado desconocido",
    "ensayo.estado.AVAILABLE": "Disponible (uso compasivo)",
    "ensayo.estado.NO_LONGER_AVAILABLE": "Ya no disponible",
    "ensayo.fase.EARLY_PHASE1": "Fase 1 temprana",
    "ensayo.fase.PHASE1": "Fase 1",
    "ensayo.fase.PHASE2": "Fase 2",
    "ensayo.fase.PHASE3": "Fase 3",
    "ensayo.fase.PHASE4": "Fase 4",
    "ensayo.fase.OBSERVATIONAL": "Estudio observacional",
    "res.sinEnsayos": "Todavía no hay ensayos",
    "res.sinEnsayos.p": "Los ensayos de ClinicalTrials.gov se añaden en la búsqueda diaria.",
    "ficha.responsables": "Investigadores responsables",
    "ficha.patrocinador": "Promotor",
    "ficha.estado": "Estado del ensayo",
    "ficha.fase": "Fase",
    "ficha.inicio": "Inicio",
    "ficha.registro": "Registro",
    "ficha.tipo": "Tipo",
    "ficha.avisoEnsayo": "Para saber si puedes participar, consulta los requisitos y los centros en ClinicalTrials.gov y habla con tu equipo médico.",
    "ficha.verEn": "Ver en {fuente} ↗",
    "enf.titulo": "Qué enfermedad buscamos",
    "enf.intro": "Alpha Research recopila información solo sobre la distrofia muscular de cinturas por déficit de sarcoglicanos (sarcoglicanopatías). Hay muchos otros tipos de distrofia de cinturas que no se incluyen. Cada subtipo tiene un nombre antiguo y uno actual: en los artículos aparecen los dos.",
    "subtipo.alfa": "Alfa-sarcoglicano",
    "subtipo.beta": "Beta-sarcoglicano",
    "subtipo.gamma": "Gamma-sarcoglicano",
    "subtipo.delta": "Delta-sarcoglicano",
    "enf.antigua": "Nombre antiguo",
    "enf.actual": "Nombre actual",
    "enf.ver": "Ver publicaciones →",
    "enf.terminos": "Otros términos de búsqueda: sarcoglycan deficiency (deficiencia de sarcoglicanos), sarcoglycan-related muscular dystrophy (distrofia muscular relacionada con los sarcoglicanos) y limb-girdle muscular dystrophy, LGMD (distrofia muscular de cinturas).",
    "fuentes.titulo": "Fuentes fiables",
    "fuentes.intro": "Toda la información sale de estas fuentes, recomendadas por la asociación Proyecto Alpha. Las tres primeras se consultan automáticamente cada día; Dialnet y Google Scholar no permiten la descarga automática, así que te dejamos la búsqueda preparada.",
    "fuentes.auto": "Cada día",
    "fuentes.manual": "Búsqueda preparada",
    "fuentes.PubMed": "Medicina, enfermería, genética, biomedicina y ciencias de la salud.",
    "fuentes.ClinicalTrials.gov": "Registro de ensayos clínicos, tratamientos experimentales y estudios de investigación clínica.",
    "fuentes.SciELO": "Ciencias de la salud, psicología, educación y ciencias sociales. Artículos de acceso abierto.",
    "fuentes.Dialnet": "Psicología, educación, ciencias sociales y humanidades. Principalmente publicaciones en castellano.",
    "fuentes.Google Scholar": "Artículos científicos, tesis y publicaciones académicas de todas las disciplinas.",
    "fuentes.registros": "{n} registros en Alpha Research",
    "fuentes.verAqui": "Ver aquí",
    "fuentes.buscarEn": "Buscar en {fuente} ↗",
    "fuentes.web": "Ir a la web ↗",
  },

  en: {
    "doc.titulo": "Alpha Research · Publications on sarcoglycanopathies",
    "doc.descripcion": "Search engine for scientific publications and clinical trials on sarcoglycan-deficient limb-girdle muscular dystrophy, updated daily from trusted sources.",
    "saltar": "Skip to publications",
    "marca.inicio": "Alpha Research, home",
    "marca.lema": "Research on sarcoglycanopathies",
    "menu.etiqueta": "Main",
    "menu.publicaciones": "Publications",
    "menu.como": "How it works",
    "menu.api": "API",
    "menu.colabora": "Support us ↗",
    "idioma.boton": "Change language",
    "portada.antetitulo": "Limb-girdle muscular dystrophy · LGMD R3–R6",
    "portada.titular": "All the research on sarcoglycanopathies, <em>in one place.</em>",
    "portada.entradilla": "Every day we collect new scientific publications and clinical trials from trusted sources (PubMed, ClinicalTrials.gov and SciELO) so that patients, families and researchers can find them easily.",
    "buscador.etiqueta": "Search publications",
    "buscador.q": "Search titles and abstracts",
    "buscador.q.ph": "Search by topic: sarcoglycan, gene therapy, variant…",
    "buscador.buscar": "Search",
    "buscador.autor": "Author",
    "buscador.autor.ph": "Author's surname",
    "buscador.desde": "Published from",
    "buscador.hasta": "To",
    "buscador.limpiar": "Clear",
    "buscador.frecuentes": "Popular searches:",
    "cifras.total": "publications collected",
    "cifras.cadaDia": "Every day",
    "cifras.auto": "automatic update",
    "cifras.fuente": "recommended by Proyecto Alpha",
    "cifras.ultima": "last automatic update",
    "cifras.cadaDiaHora": "Every day, {hora}:00",
    "pub.titulo": "Publications",
    "pub.paginas": "Result pages",
    "como.titulo": "How it works",
    "como.1.t": "Daily search",
    "como.1.p": "Every morning the system queries PubMed, ClinicalTrials.gov and SciELO and collects the latest on sarcoglycan-deficient limb-girdle muscular dystrophy (LGMD R3–R6), and nothing else.",
    "como.2.t": "Our own database",
    "como.2.p": "Articles are stored on our PostgreSQL server, without duplicates and with a daily backup.",
    "como.3.t": "Open access",
    "como.3.p": "Anyone can search by topic, subtype, source, author or date, separate scientific information from trials with patients and open the original.",
    "colabora.titulo": "We walk with the hope of finding a cure.",
    "colabora.texto": "The Proyecto Alpha association supports affected people and their families and promotes research into these diseases.",
    "colabora.boton": "Support Proyecto Alpha ↗",
    "pie.texto": "Search engine for scientific publications on sarcoglycanopathies. A project of the Network Computer Systems Administration (ASIX) course.",
    "pie.aviso": "The information on this website does not replace the advice of a healthcare professional.",
    "pie.explorar": "Explore",
    "pie.docs": "API documentation",
    "pie.enlaces": "Links",
    "pie.asociacion": "Proyecto Alpha association ↗",
    "estado.comprobando": "Checking the service…",
    "estado.ok": "Service running",
    "estado.sinBD": "Database unavailable",
    "estado.caido": "Service unavailable",
    "ingesta.ultima": "Last search: {fecha} ({nuevos} new)",
    "ingesta.fallo": "The last search failed ({fecha})",
    "ingesta.proxima": "Next: {cuando}",
    "fecha.sin": "No date",
    "fecha.sf": "n.d.",
    "fecha.hoy": "today at {hora}",
    "fecha.manana": "tomorrow at {hora}",
    "fecha.ayer": "yesterday at {hora}",
    "fecha.dia": "{dia} at {hora}",
    "autores.no": "Authors not available",
    "autores.mas": "{lista} and {n} more",
    "buscando": "Searching…",
    "error.cargar": "Publications could not be loaded",
    "error.cargar.p": "Check your connection or try again in a few minutes.",
    "tarjeta.publicado": "Published on {fecha}.",
    "tarjeta.ver": "View details →",
    "res.ninguno": "No results",
    "res.ninguno.p": "Try other words or remove a filter.",
    "res.vacio": "No publications yet",
    "res.vacio.p": "The daily search of the sources will add them automatically.",
    "res.para": " for “{q}”",
    "res.rango": "{desde}–{hasta} of {total} results{busqueda} · newest first",
    "res.uno": "{total} result{busqueda} · newest first",
    "res.varios": "{total} results{busqueda} · newest first",
    "pag.anterior": "Previous page",
    "pag.siguiente": "Next page",
    "pag.n": "Page {n}",
    "ficha.cargando": "Loading…",
    "ficha.cerrar": "Close",
    "ficha.autores": "Authors",
    "ficha.autores.no": "Not available",
    "ficha.revista": "Journal",
    "ficha.publicado": "Published",
    "ficha.fuente": "Source",
    "ficha.anadido": "Added",
    "ficha.resumen": "Summary",
    "ficha.abstract": "Abstract",
    "trad.aviso": "Title and abstract machine-translated.",
    "trad.verOriginal": "Show original",
    "trad.verTraduccion": "Show translation",
    "ficha.sinResumen": "The full abstract is available on {fuente}.",
    "ficha.claves": "Keywords",
    "ficha.doi": "Full text ↗",
    "ficha.cita": "Copy citation",
    "ficha.citaOk": "Citation copied to clipboard",
    "ficha.noEncontrada": "Publication not found",
    "ficha.noEncontrada.p": "The link may be wrong.",
    "ficha.error": "Could not be loaded",
    "ficha.error.p": "Try again in a few minutes.",
    "cita.sf": "n.d.",
    "menu.enfermedad": "The disease",
    "menu.fuentes": "Sources",
    "buscador.subtipo": "Sarcoglycan",
    "buscador.subtipo.todos": "All",
    "subtipo.alfa.op": "Alpha · LGMD2D / LGMDR3",
    "subtipo.beta.op": "Beta · LGMD2E / LGMDR4",
    "subtipo.gamma.op": "Gamma · LGMD2C / LGMDR5",
    "subtipo.delta.op": "Delta · LGMD2F / LGMDR6",
    "buscador.fuente": "Source",
    "buscador.fuente.todas": "All",
    "cifras.fuentes": "5 trusted sources",
    "cifras.autoFuentes": "automatic update from the sources",
    "pestanas.etiqueta": "Type of information",
    "pestanas.todo": "All",
    "pestanas.investigacion": "Information from doctors and scientists",
    "pestanas.ensayo": "Trials and studies with patients",
    "pestanas.explica.todo": "Everything collected: articles by doctors and scientists and trials with patients.",
    "pestanas.explica.investigacion": "Articles by doctors and scientists: reviews, laboratory studies, genetics, animal models and case reports.",
    "pestanas.explica.ensayo": "Clinical trials, experimental treatments and studies carried out with real patients, whether they succeed or not.",
    "tipo.investigacion": "Scientific information",
    "tipo.ensayo": "Trial with patients",
    "ensayo.estado.RECRUITING": "Recruiting",
    "ensayo.estado.NOT_YET_RECRUITING": "Not yet recruiting",
    "ensayo.estado.ENROLLING_BY_INVITATION": "Enrolling by invitation",
    "ensayo.estado.ACTIVE_NOT_RECRUITING": "Active, not recruiting",
    "ensayo.estado.COMPLETED": "Completed",
    "ensayo.estado.SUSPENDED": "Suspended",
    "ensayo.estado.TERMINATED": "Terminated",
    "ensayo.estado.WITHDRAWN": "Withdrawn",
    "ensayo.estado.UNKNOWN": "Unknown status",
    "ensayo.estado.AVAILABLE": "Available (expanded access)",
    "ensayo.estado.NO_LONGER_AVAILABLE": "No longer available",
    "ensayo.fase.EARLY_PHASE1": "Early phase 1",
    "ensayo.fase.PHASE1": "Phase 1",
    "ensayo.fase.PHASE2": "Phase 2",
    "ensayo.fase.PHASE3": "Phase 3",
    "ensayo.fase.PHASE4": "Phase 4",
    "ensayo.fase.OBSERVATIONAL": "Observational study",
    "res.sinEnsayos": "No trials yet",
    "res.sinEnsayos.p": "Trials from ClinicalTrials.gov are added by the daily search.",
    "ficha.responsables": "Principal investigators",
    "ficha.patrocinador": "Sponsor",
    "ficha.estado": "Trial status",
    "ficha.fase": "Phase",
    "ficha.inicio": "Start",
    "ficha.registro": "Registry",
    "ficha.tipo": "Type",
    "ficha.avisoEnsayo": "To find out whether you can take part, check the eligibility criteria and sites on ClinicalTrials.gov and talk to your medical team.",
    "ficha.verEn": "View on {fuente} ↗",
    "enf.titulo": "Which disease we cover",
    "enf.intro": "Alpha Research only collects information on sarcoglycan-deficient limb-girdle muscular dystrophy (sarcoglycanopathies). There are many other types of limb-girdle dystrophy that are not included. Each subtype has an old and a current name: articles use both.",
    "subtipo.alfa": "Alpha-sarcoglycan",
    "subtipo.beta": "Beta-sarcoglycan",
    "subtipo.gamma": "Gamma-sarcoglycan",
    "subtipo.delta": "Delta-sarcoglycan",
    "enf.antigua": "Old name",
    "enf.actual": "Current name",
    "enf.ver": "See publications →",
    "enf.terminos": "Other search terms: sarcoglycan deficiency, sarcoglycan-related muscular dystrophy and limb-girdle muscular dystrophy (LGMD).",
    "fuentes.titulo": "Trusted sources",
    "fuentes.intro": "All the information comes from these sources, recommended by the Proyecto Alpha association. The first three are queried automatically every day; Dialnet and Google Scholar do not allow automatic downloads, so we give you the search ready to run.",
    "fuentes.auto": "Daily",
    "fuentes.manual": "Ready-made search",
    "fuentes.PubMed": "Medicine, nursing, genetics, biomedicine and health sciences.",
    "fuentes.ClinicalTrials.gov": "Registry of clinical trials, experimental treatments and clinical research studies.",
    "fuentes.SciELO": "Health sciences, psychology, education and social sciences. Open-access articles.",
    "fuentes.Dialnet": "Psychology, education, social sciences and humanities. Mainly publications in Spanish.",
    "fuentes.Google Scholar": "Scientific articles, theses and academic publications in all disciplines.",
    "fuentes.registros": "{n} records in Alpha Research",
    "fuentes.verAqui": "See here",
    "fuentes.buscarEn": "Search {fuente} ↗",
    "fuentes.web": "Go to website ↗",
  },

  ca: {
    "doc.titulo": "Alpha Research · Publicacions sobre sarcoglicanopaties",
    "doc.descripcion": "Cercador de publicacions científiques i assajos clínics sobre distròfia muscular de cintures per dèficit de sarcoglicans, actualitzat cada dia des de fonts fiables.",
    "saltar": "Salta a les publicacions",
    "marca.inicio": "Alpha Research, inici",
    "marca.lema": "Recerca en sarcoglicanopaties",
    "menu.etiqueta": "Principal",
    "menu.publicaciones": "Publicacions",
    "menu.como": "Com funciona",
    "menu.api": "API",
    "menu.colabora": "Col·labora ↗",
    "idioma.boton": "Canvia l'idioma",
    "portada.antetitulo": "Distròfia muscular de cintures · LGMD R3–R6",
    "portada.titular": "Tota la recerca sobre sarcoglicanopaties, <em>en un sol lloc.</em>",
    "portada.entradilla": "Cada dia recopilem les noves publicacions científiques i els assajos clínics de fonts fiables (PubMed, ClinicalTrials.gov i SciELO) perquè pacients, famílies i investigadors els trobin de manera senzilla.",
    "buscador.etiqueta": "Cerca publicacions",
    "buscador.q": "Cerca en títols i resums",
    "buscador.q.ph": "Cerca per tema: sarcoglycan, gene therapy, variant…",
    "buscador.buscar": "Cerca",
    "buscador.autor": "Autor",
    "buscador.autor.ph": "Cognom de l'autor",
    "buscador.desde": "Publicat des de",
    "buscador.hasta": "Fins a",
    "buscador.limpiar": "Esborra",
    "buscador.frecuentes": "Cerques freqüents:",
    "cifras.total": "publicacions recopilades",
    "cifras.cadaDia": "Cada dia",
    "cifras.auto": "actualització automàtica",
    "cifras.fuente": "recomanades per Proyecto Alpha",
    "cifras.ultima": "última actualització automàtica",
    "cifras.cadaDiaHora": "Cada dia, {hora} h",
    "pub.titulo": "Publicacions",
    "pub.paginas": "Pàgines de resultats",
    "como.titulo": "Com funciona",
    "como.1.t": "Cerca diària",
    "como.1.p": "Cada matí el sistema consulta PubMed, ClinicalTrials.gov i SciELO i recull el més recent sobre la distròfia de cintures per dèficit de sarcoglicans (LGMD R3–R6), i res més.",
    "como.2.t": "Base de dades pròpia",
    "como.2.p": "Els articles es desen al nostre servidor PostgreSQL, sense duplicats i amb còpia de seguretat diària.",
    "como.3.t": "Consulta oberta",
    "como.3.p": "Qualsevol persona pot cercar per tema, subtipus, font, autor o data, separar la informació científica dels assajos amb pacients i obrir l'original.",
    "colabora.titulo": "Caminem amb l'esperança de trobar una cura.",
    "colabora.texto": "L'associació Proyecto Alpha dona suport a les persones afectades i a les seves famílies i impulsa la recerca d'aquestes malalties.",
    "colabora.boton": "Col·labora amb Proyecto Alpha ↗",
    "pie.texto": "Cercador de publicacions científiques sobre sarcoglicanopaties. Projecte del cicle d'Administració de Sistemes Informàtics en Xarxa (ASIX).",
    "pie.aviso": "La informació d'aquest web no substitueix l'opinió d'un professional sanitari.",
    "pie.explorar": "Explora",
    "pie.docs": "Documentació de l'API",
    "pie.enlaces": "Enllaços",
    "pie.asociacion": "Associació Proyecto Alpha ↗",
    "estado.comprobando": "Comprovant el servei…",
    "estado.ok": "Servei en funcionament",
    "estado.sinBD": "Base de dades no disponible",
    "estado.caido": "Servei no disponible",
    "ingesta.ultima": "Darrera cerca: {fecha} ({nuevos} noves)",
    "ingesta.fallo": "La darrera cerca ha fallat ({fecha})",
    "ingesta.proxima": "Propera: {cuando}",
    "fecha.sin": "Sense data",
    "fecha.sf": "s/d",
    "fecha.hoy": "avui a les {hora}",
    "fecha.manana": "demà a les {hora}",
    "fecha.ayer": "ahir a les {hora}",
    "fecha.dia": "{dia} a les {hora}",
    "autores.no": "Autors no disponibles",
    "autores.mas": "{lista} i {n} més",
    "buscando": "Cercant…",
    "error.cargar": "No s'han pogut carregar les publicacions",
    "error.cargar.p": "Comprova la connexió o torna-ho a provar d'aquí a uns minuts.",
    "tarjeta.publicado": "Publicat el {fecha}.",
    "tarjeta.ver": "Veure fitxa →",
    "res.ninguno": "No hi ha resultats",
    "res.ninguno.p": "Prova amb altres paraules, en anglès, o treu algun filtre.",
    "res.vacio": "Encara no hi ha publicacions",
    "res.vacio.p": "La cerca diària a les fonts les anirà afegint automàticament.",
    "res.para": " per a «{q}»",
    "res.rango": "{desde}–{hasta} de {total} resultats{busqueda} · més recents primer",
    "res.uno": "{total} resultat{busqueda} · més recents primer",
    "res.varios": "{total} resultats{busqueda} · més recents primer",
    "pag.anterior": "Pàgina anterior",
    "pag.siguiente": "Pàgina següent",
    "pag.n": "Pàgina {n}",
    "ficha.cargando": "Carregant…",
    "ficha.cerrar": "Tanca",
    "ficha.autores": "Autors",
    "ficha.autores.no": "No disponibles",
    "ficha.revista": "Revista",
    "ficha.publicado": "Publicat",
    "ficha.fuente": "Font",
    "ficha.anadido": "Afegit",
    "ficha.resumen": "Resum",
    "ficha.abstract": "Resum",
    "trad.aviso": "Títol i resum traduïts automàticament.",
    "trad.verOriginal": "Veure l'original",
    "trad.verTraduccion": "Veure la traducció",
    "ficha.sinResumen": "El resum complet està disponible a {fuente}.",
    "ficha.claves": "Paraules clau",
    "ficha.doi": "Text complet ↗",
    "ficha.cita": "Copia la cita",
    "ficha.citaOk": "Cita copiada al porta-retalls",
    "ficha.noEncontrada": "Publicació no trobada",
    "ficha.noEncontrada.p": "Pot ser que l'enllaç sigui incorrecte.",
    "ficha.error": "No s'ha pogut carregar",
    "ficha.error.p": "Torna-ho a provar d'aquí a uns minuts.",
    "cita.sf": "s. d.",
    "menu.enfermedad": "La malaltia",
    "menu.fuentes": "Fonts",
    "buscador.subtipo": "Sarcoglicà",
    "buscador.subtipo.todos": "Tots",
    "subtipo.alfa.op": "Alfa · LGMD2D / LGMDR3",
    "subtipo.beta.op": "Beta · LGMD2E / LGMDR4",
    "subtipo.gamma.op": "Gamma · LGMD2C / LGMDR5",
    "subtipo.delta.op": "Delta · LGMD2F / LGMDR6",
    "buscador.fuente": "Font",
    "buscador.fuente.todas": "Totes",
    "cifras.fuentes": "5 fonts fiables",
    "cifras.autoFuentes": "actualització automàtica de les fonts",
    "pestanas.etiqueta": "Tipus d'informació",
    "pestanas.todo": "Tot",
    "pestanas.investigacion": "Informació de metges i científics",
    "pestanas.ensayo": "Assajos i estudis amb pacients",
    "pestanas.explica.todo": "Tota la informació recopilada: articles de metges i científics i assajos amb pacients.",
    "pestanas.explica.investigacion": "Articles de metges i científics: revisions, estudis de laboratori, genètica, models animals i casos clínics.",
    "pestanas.explica.ensayo": "Assajos clínics, tractaments experimentals i estudis fets amb pacients reals, tant si surten bé com si no.",
    "tipo.investigacion": "Informació científica",
    "tipo.ensayo": "Assaig amb pacients",
    "ensayo.estado.RECRUITING": "Busca participants",
    "ensayo.estado.NOT_YET_RECRUITING": "Encara no busca participants",
    "ensayo.estado.ENROLLING_BY_INVITATION": "Participació per invitació",
    "ensayo.estado.ACTIVE_NOT_RECRUITING": "En curs, sense nous participants",
    "ensayo.estado.COMPLETED": "Finalitzat",
    "ensayo.estado.SUSPENDED": "Suspès",
    "ensayo.estado.TERMINATED": "Interromput",
    "ensayo.estado.WITHDRAWN": "Retirat",
    "ensayo.estado.UNKNOWN": "Estat desconegut",
    "ensayo.estado.AVAILABLE": "Disponible (ús compassiu)",
    "ensayo.estado.NO_LONGER_AVAILABLE": "Ja no disponible",
    "ensayo.fase.EARLY_PHASE1": "Fase 1 primerenca",
    "ensayo.fase.PHASE1": "Fase 1",
    "ensayo.fase.PHASE2": "Fase 2",
    "ensayo.fase.PHASE3": "Fase 3",
    "ensayo.fase.PHASE4": "Fase 4",
    "ensayo.fase.OBSERVATIONAL": "Estudi observacional",
    "res.sinEnsayos": "Encara no hi ha assajos",
    "res.sinEnsayos.p": "Els assajos de ClinicalTrials.gov s'afegeixen a la cerca diària.",
    "ficha.responsables": "Investigadors responsables",
    "ficha.patrocinador": "Promotor",
    "ficha.estado": "Estat de l'assaig",
    "ficha.fase": "Fase",
    "ficha.inicio": "Inici",
    "ficha.registro": "Registre",
    "ficha.tipo": "Tipus",
    "ficha.avisoEnsayo": "Per saber si hi pots participar, consulta els requisits i els centres a ClinicalTrials.gov i parla amb el teu equip mèdic.",
    "ficha.verEn": "Veure a {fuente} ↗",
    "enf.titulo": "Quina malaltia cerquem",
    "enf.intro": "Alpha Research només recopila informació sobre la distròfia muscular de cintures per dèficit de sarcoglicans (sarcoglicanopaties). Hi ha molts altres tipus de distròfia de cintures que no s'hi inclouen. Cada subtipus té un nom antic i un d'actual: als articles hi apareixen tots dos.",
    "subtipo.alfa": "Alfa-sarcoglicà",
    "subtipo.beta": "Beta-sarcoglicà",
    "subtipo.gamma": "Gamma-sarcoglicà",
    "subtipo.delta": "Delta-sarcoglicà",
    "enf.antigua": "Nom antic",
    "enf.actual": "Nom actual",
    "enf.ver": "Veure publicacions →",
    "enf.terminos": "Altres termes de cerca: sarcoglycan deficiency (deficiència de sarcoglicans), sarcoglycan-related muscular dystrophy (distròfia muscular relacionada amb els sarcoglicans) i limb-girdle muscular dystrophy, LGMD (distròfia muscular de cintures).",
    "fuentes.titulo": "Fonts fiables",
    "fuentes.intro": "Tota la informació surt d'aquestes fonts, recomanades per l'associació Proyecto Alpha. Les tres primeres es consulten automàticament cada dia; Dialnet i Google Scholar no permeten la descàrrega automàtica, així que et deixem la cerca preparada.",
    "fuentes.auto": "Cada dia",
    "fuentes.manual": "Cerca preparada",
    "fuentes.PubMed": "Medicina, infermeria, genètica, biomedicina i ciències de la salut.",
    "fuentes.ClinicalTrials.gov": "Registre d'assajos clínics, tractaments experimentals i estudis de recerca clínica.",
    "fuentes.SciELO": "Ciències de la salut, psicologia, educació i ciències socials. Articles d'accés obert.",
    "fuentes.Dialnet": "Psicologia, educació, ciències socials i humanitats. Principalment publicacions en castellà.",
    "fuentes.Google Scholar": "Articles científics, tesis i publicacions acadèmiques de totes les disciplines.",
    "fuentes.registros": "{n} registres a Alpha Research",
    "fuentes.verAqui": "Veure-ho aquí",
    "fuentes.buscarEn": "Cercar a {fuente} ↗",
    "fuentes.web": "Anar al web ↗",
  },
};

// ---------------------------------------------------------------------------

function idiomaInicial() {
  // 1) ?lang=ca en la dirección (enlaces compartidos), 2) el elegido antes, 3) el del navegador
  const deURL = new URLSearchParams(location.search).get("lang");
  if (deURL && IDIOMAS[deURL]) return deURL;
  try {
    const guardado = localStorage.getItem("idioma");
    if (guardado && IDIOMAS[guardado]) return guardado;
  } catch { /* sin localStorage */ }
  const nav = (navigator.language || "es").slice(0, 2).toLowerCase();
  return IDIOMAS[nav] ? nav : "es";
}

let idiomaActual = idiomaInicial();
const alCambiarIdioma = [];

// t("res.rango", { desde: 1, hasta: 10 }) -> texto traducido con los valores
function t(clave, valores = {}) {
  const texto = TEXTOS[idiomaActual][clave] ?? TEXTOS.es[clave] ?? clave;
  return texto.replace(/\{(\w+)\}/g, (_, k) => (k in valores ? valores[k] : `{${k}}`));
}

function locale() {
  return IDIOMAS[idiomaActual].locale;
}

// Traduce todo lo que tenga data-i18n* en la página
function traducirPagina() {
  document.documentElement.lang = idiomaActual;
  document.title = t("doc.titulo");
  document.querySelector('meta[name="description"]')?.setAttribute("content", t("doc.descripcion"));
  document.querySelectorAll("[data-i18n]").forEach((n) => { n.textContent = t(n.dataset.i18n); });
  // Solo para textos nuestros con etiquetas sencillas (<em>), nunca datos de la API
  document.querySelectorAll("[data-i18n-html]").forEach((n) => { n.innerHTML = t(n.dataset.i18nHtml); });
  document.querySelectorAll("[data-i18n-ph]").forEach((n) => { n.placeholder = t(n.dataset.i18nPh); });
  document.querySelectorAll("[data-i18n-aria]").forEach((n) => { n.setAttribute("aria-label", t(n.dataset.i18nAria)); });
}

// La dirección lleva ?lang=en|ca para que un enlace compartido abra en ese idioma
function ponerIdiomaEnURL() {
  const p = new URLSearchParams(location.search);
  if (idiomaActual === "es") p.delete("lang"); else p.set("lang", idiomaActual);
  const url = location.pathname + (p.toString() ? `?${p}` : "") + location.hash;
  history.replaceState(history.state, "", url);
}

function cambiarIdioma(codigo) {
  if (!IDIOMAS[codigo]) return;
  idiomaActual = codigo;
  try { localStorage.setItem("idioma", codigo); } catch { /* sin localStorage */ }
  ponerIdiomaEnURL();
  traducirPagina();
  pintarSelector();
  alCambiarIdioma.forEach((fn) => fn(codigo));
}

// ---------------------------------------------------------------------------
// Selector: círculo con la bandera + menú desplegable
// ---------------------------------------------------------------------------

function pintarSelector() {
  const boton = document.getElementById("idioma-boton");
  const lista = document.getElementById("idioma-lista");
  if (!boton || !lista) return;

  boton.querySelector("img").src = IDIOMAS[idiomaActual].bandera;
  boton.title = IDIOMAS[idiomaActual].nombre;
  boton.setAttribute("aria-label", `${t("idioma.boton")} (${IDIOMAS[idiomaActual].nombre})`);

  lista.replaceChildren(...Object.entries(IDIOMAS).map(([codigo, idioma]) => {
    const li = document.createElement("li");
    const b = document.createElement("button");
    b.type = "button";
    b.setAttribute("role", "menuitemradio");
    b.setAttribute("aria-checked", codigo === idiomaActual ? "true" : "false");
    b.lang = codigo;
    const img = document.createElement("img");
    b.title = idioma.nombre;              // como en la web de Proyecto Alpha: solo banderas
    b.setAttribute("aria-label", idioma.nombre);
    img.src = idioma.bandera; img.alt = ""; img.width = 18; img.height = 12;
    b.append(img);
    b.addEventListener("click", () => { cerrarSelector(); cambiarIdioma(codigo); boton.focus(); });
    li.append(b);
    return li;
  }));
}

function abrirSelector() {
  document.getElementById("idioma-lista").classList.remove("oculto");
  document.getElementById("idioma-boton").setAttribute("aria-expanded", "true");
  document.querySelector('#idioma-lista [aria-checked="true"]')?.focus();
}

function cerrarSelector() {
  document.getElementById("idioma-lista").classList.add("oculto");
  document.getElementById("idioma-boton").setAttribute("aria-expanded", "false");
}

function iniciarSelector() {
  const boton = document.getElementById("idioma-boton");
  const lista = document.getElementById("idioma-lista");
  if (!boton || !lista) return;
  boton.addEventListener("click", (e) => {
    e.stopPropagation();
    lista.classList.contains("oculto") ? abrirSelector() : cerrarSelector();
  });
  document.addEventListener("click", (e) => { if (!e.target.closest(".idioma")) cerrarSelector(); });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && !lista.classList.contains("oculto")) { cerrarSelector(); boton.focus(); }
  });
  pintarSelector();
}

if (new URLSearchParams(location.search).has("lang") || idiomaActual !== "es") ponerIdiomaEnURL();
traducirPagina();
iniciarSelector();

window.I18N = { t, locale, cambiarIdioma, alCambiar: (fn) => alCambiarIdioma.push(fn), actual: () => idiomaActual };
})();
