---
name: rsl-tesis
description: >-
  Guía paso a paso y reanudable para ejecutar una Revisión Sistemática de
  Literatura (RSL / SLR) reproducible de punta a punta para cualquier tema y
  cualquier revista científica: desde diagnóstico de estado actual, acceso a
  bases de datos, PICO, búsquedas adaptadas, deduplicación, cribado por lotes
  con multiagentes, enriquecimiento, separación de preprints, texto completo,
  BibTeX y RSL.xlsx hasta selección rigurosa de revista objetivo (con Guide for
  Authors), redacción modular en LaTeX, auditoría visual/bibliográfica, paquete
  editorial y publicación de datos abiertos en Zenodo.
---

# Revisión Sistemática de Literatura (RSL) y Manuscrito Científico en LaTeX

Esta skill guía al asistente y al investigador **de principio a fin —o retomando desde cualquier etapa intermedia—** en cualquier dominio académico, usando como referencia metodológica [references/RSL.md](./references/RSL.md), sintaxis de buscadores en [references/sintaxis-bds.md](./references/sintaxis-bds.md), guía editorial/LaTeX en [references/guia-manuscrito-revista.md](./references/guia-manuscrito-revista.md) y la plantilla visual [resources/plantilla_RSL.xlsx](./resources/plantilla_RSL.xlsx).

## Reglas operativas no negociables

1. **Ir paso a paso y confirmar decisiones clave:** validar cada hito con el usuario antes de avanzar (accesos a BDs, preguntas PICO/RQs, revista elegida, roles CRediT y estilo de figuras).
2. **Nunca saturar la ventana de contexto:** prohibido leer completos archivos grandes (`export/*.bib`, `export/*.csv`, `cribado/deduplicados.csv`, `cribado/cribado_titulo.csv`, `Plantilla-BD.csv`, `bibtex/*.bib`). Inspeccionar esquemas, conteos y subconjuntos siempre con scripts Python cortos y delegar lotes pequeños (~25–40 artículos) a subagentes.
3. **Código y documentación reproducibles:** guardar todos los scripts de transformación en `<raiz>/scripts/` con rutas relativas (`Path(__file__).resolve().parent.parent`), registrarlos en `protocolo-rsl.md` y mantener `protocolo-rsl.md` y `AGENTS.md` en **estado actual** (sin convertirlos en *changelog*). Nunca modificar `references/RSL.md`.
4. **Regla estricta de acceso y revisión por pares:** ningún artículo sin acceso legítimo al texto completo (*Open Access*, suscripción confirmada o copia pública del autor) debe quedar en la síntesis final. Separar explícitamente preprints no arbitrados antes de la síntesis de texto completo.
5. **No sobrescribir trabajo previo:** una vez iniciadas ediciones manuales, traducciones o extracción en `Plantilla-BD.csv`, **no volver a ejecutar `generar_plantilla_bd.py`**; usar solo scripts incrementales y `generar_rsl_excel.py`.
6. **Verificación en fuentes oficiales:** nunca asumir alcance, APC o modalidad de revisión de una revista sin leer su *Aims & Scope* y *Guide for Authors* oficiales vigentes.

---

## Paso 0 — Diagnóstico de punto de entrada (desde cero o continuación)

Antes de ejecutar cualquier paso, inspeccionar rápidamente el directorio de trabajo (sin leer archivos grandes) para detectar qué artefactos existen (`proyecto-investigacion.md`, `protocolo-rsl.md`, `export/`, `cribado/`, `Plantilla-BD.csv`, `articulos_pdf/`, `bibtex/`, `manuscrito/`) y acordar con el usuario desde qué bloque empezar:

- **Bloque A — Desde cero (Pasos 1–4):** tema, diagnóstico de acceso a bases, formulación PICO/RQs y diseño de consultas.
- **Bloque B — Procesamiento y cribado (Pasos 5–9):** registro de búsquedas, deduplicación, cribado por título y resolución de dudas por resumen hasta `Plantilla-BD.csv` inicial y `RSL.xlsx`.
- **Bloque C — Rigor a texto completo (Pasos 10–11):** metadatos externos (Scimago/OpenAlex/países), separación de preprints, descarga de PDFs, conversión a Markdown, extracción a texto completo, `bibtex/` y `RSL.xlsx` final.
- **Bloque D — Artículo de revista en LaTeX y envío (Pasos 12–16):** evaluación y elección de revista con *Guide for Authors*, síntesis por subagentes, compilación LaTeX auditada, paquete editorial y paquete de replicación Zenodo.

---

## Bloque A: Planificación y Búsqueda (Pasos 1–4)

### Paso 1 — Recibir el tema y el proyecto de tesis
1. Pedir al usuario su **tema o título de investigación**, idioma objetivo de la RSL y si el propósito es tesis, artículo de revista o ambos.
2. Sugerirle convertir su plan o proyecto de tesis (`.docx` o `.pdf`) a Markdown en la raíz (`proyecto-investigacion.md`) para alinear variables, problema, objetivos y constructos teóricos.

### Paso 2 — Diagnóstico obligatorio de acceso a bases de datos
Antes de diseñar consultas:
1. **Preguntar explícitamente** a qué bases de datos científicas tiene acceso institucional o personal (p. ej., Web of Science, ScienceDirect, Scopus, IEEE Xplore / IEEE CSDL, ACM Digital Library, SpringerLink, PubMed/Embase si es área de salud, ERIC si es educación), evitando incluir bases ajenas al dominio de estudio.
2. Si el usuario posee membresía **IEEE Computer Society**, recordarle que el acceso correspondiente es `https://www.computer.org/csdl/home` (CSDL) y no necesariamente todo IEEE Xplore.
3. Para cualquier base no documentada en [references/sintaxis-bds.md](./references/sintaxis-bds.md), verificar primero en la web las reglas exactas de su búsqueda avanzada (campos, límites de conectores booleanos, comodines y formato de exportación).

### Paso 3 — Formulación PICO y subpreguntas teóricas (Fase 1)
1. Apoyarse en [references/RSL.md](./references/RSL.md) (solo lectura) para elegir el marco adecuado (**PICO**, PICo o SPIDER).
2. Formular:
   - **1 pregunta principal estructurada (`P0`)**.
   - **4–5 subpreguntas derivadas (`P1`–`Pn`)** con balance teórico/conceptual (evitando limitarlas a detalles meramente instrumentales).
   - **Criterios de inclusión y exclusión** (rango de años, idioma, tipo de documento revisado por pares y regla estricta de acceso a texto completo).
3. Tras aprobación del usuario, guardar `protocolo-rsl.md`, copiar los scripts base de [scripts/](./scripts/) a `<raiz>/scripts/` y ejecutar:
   ```bash
   python3 scripts/init_rsl.py
   ```

### Paso 4 — Diseño y ejecución de búsquedas (`PX × BD`, Fase 2)
1. Adaptar cada pregunta (`P0`–`Pn`) a la sintaxis exacta de cada BD confirmada según [references/sintaxis-bds.md](./references/sintaxis-bds.md).
2. Calibrar iterativamente si una consulta arroja muy pocos resultados (ampliar sinónimos `OR`) o demasiado ruido (acotar a título/resumen/palabras clave).
3. Indicar al usuario que exporte cada `PX × BD` en `export/` con nombres ordenados (`p{x}-wos.bib`, `p{x}-sd.bib`, `p{x}-ieee-results.csv`, `p{x}-scopus.csv`, etc.) registrando los filtros aplicados.

---

## Bloque B: Deduplicación, Cribado y Plantilla Inicial (Pasos 5–9)

### Paso 5 — Conteo y registro reproducible en `Plantilla-Busqueda.csv`
1. Verificar esquemas y detectar archivos duplicados por error vía SHA-256:
   ```bash
   python3 scripts/inspect_exports.py
   ```
2. Registrar todas las búsquedas en `Plantilla-Busqueda.csv`:
   ```bash
   python3 scripts/registrar_busquedas.py
   ```

### Paso 6 — Deduplicación conservando toda la metadata
1. Ejecutar deduplicación determinista (Pasada 1 por DOI normalizado exacto; Pasada 2 por título normalizado exacto con compatibilidad de año/autor), conservando todas las columnas originales:
   ```bash
   python3 scripts/deduplicar.py
   ```
   Genera `cribado/deduplicados.csv` y `cribado/duplicados_auditoria.csv`.

### Paso 7 — Cribado por título con multiagentes (lotes de ~30)
1. Dividir `cribado/deduplicados.csv` en lotes de títulos (sin resúmenes):
   ```bash
   python3 scripts/preparar_lotes_cribado.py
   ```
2. Lanzar subagentes evaluadores (`title-screener`) en paralelo con el contexto del tema, `P0`–`Pn` y criterios I/E para clasificar cada registro como `INCLUIR`, `EXCLUIR` o `DUDA` en `cribado/lotes_salida/`.
3. Validar integridad 1:1 de `ID`/títulos y consolidar:
   ```bash
   python3 scripts/consolidar_cribado.py
   ```

### Paso 8 — Resolución de dudas por resumen y poblamiento inicial de `Plantilla-BD.csv`
1. Empaquetar los casos `DUDA` con su resumen en lotes (~25–30):
   ```bash
   python3 scripts/preparar_lotes_dudas.py
   ```
2. Resolver definitivamente cada `DUDA` con subagentes (`abstract-screener`) en `INCLUIR` o `EXCLUIR` (sin dejar `DUDA`) y generar `Plantilla-BD.csv`:
   ```bash
   python3 scripts/generar_plantilla_bd.py
   ```

### Paso 9 — Generación de `RSL.xlsx`
Generar o actualizar `RSL.xlsx` (casillas simples sin `autofilter` ni `freeze_panes`, conservando la paleta de [resources/plantilla_RSL.xlsx](./resources/plantilla_RSL.xlsx)):
```bash
uv run --with openpyxl python3 scripts/generar_rsl_excel.py
```

---

## Bloque C: Metadatos, Preprints, Texto Completo y BibTeX (Pasos 10–11)

### Paso 10 — Enriquecimiento de metadatos, separación de preprints y descarga de PDFs
1. **Metadatos reproducibles (vía scripts):** completar acceso abierto y enlaces directos (Unpaywall/OpenAlex), años/DOIs faltantes, país/URL/cuartil de revista (Scimago), país donde se desarrolló la investigación y, si el usuario lo requiere, traducción al español con glosario técnico controlado.
2. **Separación de preprints:** identificar artículos alojados en repositorios no arbitrados (`arXiv`, `SSRN`, `TechRxiv`, `PsyArXiv`, `OSF`, `ResearchSquare`, etc.), moverlos a `Plantilla-Preprints.csv` (y hoja `Preprints` de `RSL.xlsx`) y auditarlos en `cribado/preprints_identificados.csv`.
3. **Descarga y auditoría de texto completo:** descargar los PDFs accesibles en `articulos_pdf/` (`{N°:03d} - {Título}.pdf`). Todo artículo bajo muro de pago sin acceso institucional legítimo debe anotarse en `cribado/articulos_sin_acceso.csv` y marcarse como excluido (`Pdf Accesible = No`, `Incluido para el análisis = No`).

### Paso 11 — Conversión a Markdown, extracción a texto completo y exportación BibTeX
1. Convertir los PDFs recuperados a Markdown limpio en `articulos_txt/` recortando la sección de referencias finales para optimizar contexto.
2. Empaquetar los artículos en lotes balanceados por tamaño y extraer con subagentes limpios: objetivos, tipo de investigación, participantes/datasets, técnicas/indicadores, conclusiones y evidencia específica para cada `P1`–`Pn`.
3. Consolidar `Plantilla-BD.csv`, exportar las referencias BibTeX verificadas de los incluidos finales en `bibtex/` (`todos_los_articulos.bib` + `p1.bib`..`pN.bib`) y regenerar `RSL.xlsx` (`BD`, `Busqueda`, `Documentos`, `Preprints`).

---

## Bloque D: Revista Objetivo, Manuscrito en LaTeX y Envío (Pasos 12–16)

Consultar [references/guia-manuscrito-revista.md](./references/guia-manuscrito-revista.md) para el detalle operativo completo de cada paso de este bloque.

### Paso 12 — Evaluación y selección de revista objetivo (cualquier revista)
1. Inspeccionar con un script corto qué revistas Q1/Q2 aparecen más en los estudios incluidos de `Plantilla-BD.csv` y cruzar con candidatas Q1 en SCImago que acepten explícitamente **RSL / *Review articles***.
2. Explicar claramente la diferencia entre **híbrida (\$0 por suscripción)**, **Gold OA (APC obligatorio)** y **Diamond OA (\$0 abierto)**, así como **frecuencia mensual vs. publicación continua**.
3. **Pedir al usuario el *Aims & Scope* y *Guide for Authors* oficiales** de las candidatas antes de decidir, validando que no existan moratorias temáticas, APCs inesperados ni exclusiones de alcance.
4. Confirmar con el usuario:
   - Revista definitiva y su **plantilla LaTeX oficial** (`.zip`).
   - Tipo de revisión (*single-anonymized* vs. *double-anonymized*) según la guía oficial.
   - Orden de autores, *Corresponding Author*, afiliaciones y **ORCIDs** (pueden agregarse en cualquier momento).

### Paso 13 — Datos reproducibles, auditoría RSL vs. Meta-análisis y figuras vectoriales
1. Crear script reproducible de datos del manuscrito que:
   - Verifique emparejamiento **1:1** entre los incluidos de `Plantilla-BD.csv` y `bibtex/todos_los_articulos.bib` (`0` faltantes).
   - Genere `manuscrito/datos/estadisticas_rsl.json` (embudo PRISMA, años, cuartiles, diseños, matriz de co-ocurrencia `RQ1`–`RQn`) y paquetes compactos por subpregunta (`rq1_parte*.md`, `rq2.md`..).
2. **Si se consulta por meta-análisis:** ejecutar primero una auditoría cuantitativa de fragmentación de datasets/benchmarks y disponibilidad de varianzas/DE/IC antes de decidir (evitar meta-análisis inválidos y evitar frases defensivas sobre "lo que no se hizo" en Metodología).
3. **Extraer objetivamente el inventario de indicadores empíricos** del corpus (sin pedir previamente los indicadores de la tesis para no sesgar) para incluir una tabla consolidada que respalde tanto el artículo como la operacionalización de variables de la tesis.
4. Crear script reproducible de figuras vectoriales (`matplotlib`, `pdf.fonttype=42`, `svg.fonttype='none'`), generando `.pdf` (y `.eps` si la revista lo pide) + `.svg` si el docente lo solicita, en **escala de grises de alto contraste** (con tramados/bordes) o paleta accesible para daltonismo, y **verificarlas visualmente** renderizando PNGs con `pdftoppm`.

### Paso 14 — Redacción modular del manuscrito en LaTeX con subagentes
1. Configurar `manuscrito/` con la plantilla oficial de la revista, `references.bib` (estudios primarios) y `foundations.bib` (referencias metodológicas/fundacionales como PRISMA 2020, Kitchenham, Wohlin).
2. Lanzar **subagentes paralelos (1 por `RQ`)** sobre cada paquete compacto exigiendo:
   - **Síntesis temática analítica** (nunca catálogo artículo por artículo ni ráfagas telegráficas de decimales sueltos).
   - **100% de cobertura de citas verificada programáticamente** contra `references.bib`.
   - **Tablas consolidadas por categoría/paradigma** (`booktabs` + `tabularx`, sin líneas verticales ni sombreado, ajustadas exactamente a `\columnwidth` o `\textwidth`) cuadrando 100% los conteos con las citas.
3. Redactar *Abstract* (dentro del límite exacto de palabras), *Keywords*, *Introduction*, *Background*, *Methodology* (con diagrama PRISMA), *Overview*, *Consolidation of empirical indicators*, **Discussion organizada por cada `RQ`** + implicancias + brechas abiertas + *Threats to Validity*, *Conclusion* y declaraciones obligatorias de la revista.
4. Aplicar higiene editorial: ***Sentence case*** en títulos/subtítulos/tablas/figuras (salvo regla contraria de la revista), `\FloatBarrier` antes de Conclusiones/Referencias, citas autor–año compactas (sin `longnamesfirst` si la revista usa *et al.*), escapar `&` en `.bib` y evitar cadenas largas con `/` sin espacios.

### Paso 15 — Compilación local, auditoría automatizada y QA visual
1. Compilar con `pdflatex` → `bibtex` → `pdflatex` → `pdflatex` verificando:
   - `EXIT CODE 0`, `0` errores, `0` citas o referencias indefinidas.
   - **100% de estudios primarios citados** (`0` faltantes, `0` claves inventadas).
   - `0` `Overfull \hbox > 8pt` en tablas o párrafos y paginación final exacta (`Page X of X`).
   - Cumplimiento exacto de límites de palabras (*Abstract*) y caracteres (*Highlights*).
2. Renderizar con `pdftoppm` las figuras y tablas densas a PNG e inspeccionarlas visualmente para garantizar calidad editorial.

### Paso 16 — Paquete de envío editorial y Open Science (Zenodo)
1. Generar los archivos complementarios exigidos por la revista: `highlights.txt`, `CRediT_author_statement.txt` (en archivo separado si aplica, usando los roles exactos de CRediT y distinguiendo `Data Curation` de `Software`), `cover_letter.txt` (con *Submission declaration*, encaje de alcance y justificación de extensión), `vitae.txt` y declaración transparente de IA generativa (nombrando únicamente herramientas realmente utilizadas).
2. Indicar al usuario los pasos manuales en la plataforma editorial (p. ej., generar `Declaration_of_Interest.docx` con la herramienta oficial de la editorial y, si sube fuentes LaTeX a Editorial Manager, ofrecer empaquetado plano sin subcarpetas).
3. Si la revista exige o promueve depósito de datos (p. ej. Zenodo): crear un script que construya un `.zip` curado (solo `README.md` en inglés, queries, auditorías PRISMA, `Plantilla-BD.csv`, `RSL.xlsx`, `bibtex/`, figuras y script autónomo **probado en carpeta temporal limpia** — excluyendo PDFs de terceros, guías internas y scripts de lotes/agentes). Una vez el usuario obtenga el DOI de Zenodo, insertarlo en *Data availability*, `foundations.bib` (`[dataset]`) y `cover_letter.txt`, recompilar el PDF final y sincronizar `AGENTS.md` y `protocolo-rsl.md`.
