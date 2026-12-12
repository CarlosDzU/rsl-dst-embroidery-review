# Guía de Selección de Revista, Redacción en LaTeX y Paquete de Envío (RSL / SLR)

Referencia complementaria de la skill `rsl-tesis` para llevar una Revisión Sistemática de Literatura (RSL) completada hasta un manuscrito listo para envío a cualquier revista científica indexada (Elsevier, Springer Nature, IEEE, ACM, Wiley, etc.).

---

## 1. Evaluación y Selección de Revista Objetivo (Protocolo Anti-Trampas)

Nunca recomendar ni redactar para una revista basándose solo en memoria o listados de terceros (*noapc.com*, blogs antiguos). Seguir siempre este protocolo:

1. **Señal bibliométrica del propio corpus:** ejecutar un script Python sobre `Plantilla-BD.csv` (estudios incluidos) para listar las revistas Q1/Q2 que más publican sobre el tema exacto del usuario.
2. **Filtros del usuario / asesor:**
   - Cuartil objetivo en **SCImago (SJR)** (p. ej., Q1) y verificación de editorial legítima (no depredadora).
   - **Soporte explícito de RSL / *Review articles* / *Systematic Literature Reviews*** (verificar que haya publicado al menos un *Systematic Review* reciente).
   - **Frecuencia de publicación:** mensual (12 números/año) o **publicación continua** (explicar al usuario que publicación continua suele ser igual o más rápida que mensual porque publica apenas se acepta, sin esperar cierre de número).
   - **Modelo económico / APC \$0:** explicar siempre la diferencia clave:
     - **Revista híbrida:** permite elegir ruta **Subscription (\$0 USD)** al ser aceptada (el autor no paga nada; el artículo queda cerrado bajo suscripción).
     - **Gold Open Access obligatorio:** **no tiene opción gratuita**; si aceptan el artículo, cobran APC obligatorio (salvo exención institucional o país de ingresos bajos).
     - **Diamond / Platinum Open Access:** gratis publicar y gratis leer (verificar en la web oficial que el patrocinio siga vigente).
3. **Verificación obligatoria en la página oficial (*Aims & Scope* + *Guide for Authors*):**
   - Pedir al usuario el *Aims & Scope* y *Guide for Authors* oficiales (en `.md`, `.txt` o PDF) **antes de confirmar la revista**.
   - Buscar explícitamente **exclusiones o moratorias temáticas** (p. ej., moratoria sobre IA/ML y seguridad de LLMs en *Computers & Security* desde 2024; exclusión de aplicaciones militares en *ESWA*).
   - Verificar **cambios recientes de APC** (p. ej., transición de ACM a Gold OA en 2026 o fin de patrocinios en SpringerOpen).
   - Confirmar **tipo de revisión por pares** con cita textual de la guía oficial:
     - ***Single-anonymized* (*single-blind*):** los revisores son anónimos, pero **los nombres reales, afiliaciones, ORCIDs y correo del *Corresponding Author* SÍ van en el manuscrito**.
     - ***Double-anonymized* (*double-blind*):** el manuscrito va anonimizado y los datos identificables van en una *Title Page* separada.
   - Confirmar **límites exactos:** extensión para *Review articles*, máximo de palabras del *Abstract*, rango de *Keywords*, requisitos de *Highlights* (cantidad y límite de caracteres), estilo de citas (autor–año vs. numérico), formato de figuras (`PDF`/`EPS` vs. `TIFF`/`PNG`, color online vs. impreso en papel) y política de datos abiertos.

---

## 2. Auditoría RSL vs. Meta-Análisis (Sin *AI Slop*)

Si el usuario o su docente plantea añadir un **meta-análisis**, ejecutar primero una auditoría objetiva con Python sobre `Plantilla-BD.csv`:
- Medir **fragmentación de datasets/benchmarks** (% de datasets propietarios/sintéticos y solapamiento máximo en un mismo benchmark público).
- Medir **disponibilidad de medidas de dispersión/varianza** (% de estudios que reportan DE, IC 95%, *bootstrap*, $N$ comparable o pruebas estadísticas).
- **Decisión metodológica (PRISMA 2020 / Kitchenham):**
  - Solo realizar meta-análisis formal (*random-effects*, *forest plot*, $I^2$, $Q$ de Cochran, *funnel plot*) si existe un subconjunto homogéneo con tamaños de efecto y varianzas comparables.
  - Si la heterogeneidad lo impide, posicionarlo limpiamente como **RSL con síntesis temática + inventario consolidado de indicadores empíricos**.
  - **Regla editorial:** **NO** escribir frases defensivas en la Metodología aclarando *"lo que NO hicimos"* (p. ej. *"no usamos PubMed"* o *"esto no es un meta-análisis"*). Describir positivamente la síntesis realizada y mencionar la heterogeneidad de forma neutral en *Threats to Validity*.

---

## 3. Estándares de Redacción y Maquetación en LaTeX

1. **Plantilla oficial:** pedir al usuario el `.zip` oficial de la revista (p. ej., Elsevier `els-cas-templates.zip` → `cas-dc.cls` / `cas-sc.cls`, Springer `sn-jnl`, IEEEtran) y verificar herramientas locales (`pdflatex`, `bibtex`, `latexmk`, `pdfinfo`, `pdftoppm`).
2. **Arquitectura modular y 100% trazable:**
   - Un script Python prepara `estadisticas_rsl.json` y verifica mapeo **1:1** entre `Plantilla-BD.csv` y `bibtex/todos_los_articulos.bib` (`0` sin emparejar).
   - Exportar paquetes compactos por subpregunta (`rq1.md`..`rqN.md`; dividir cualquier RQ con >50 estudios en lotes de ~30–40).
   - Separar las referencias metodológicas/fundacionales (PRISMA 2020, Kitchenham, Wohlin, marcos teóricos base) en `foundations.bib`, manteniendo `references.bib` puro con los estudios primarios.
3. **Síntesis paralela con subagentes (1 por RQ):**
   - **Prohibido redactar catálogos artículo por artículo.** Agrupar por mecanismos, taxonomías, paradigmas y hallazgos; evitar ráfagas telegráficas de decimales sueltos en prosa corrida.
   - **100% de cobertura de citas:** cada estudio incluido debe quedar citado al menos una vez con su clave BibTeX exacta, verificado programáticamente (`0` faltantes, `0` desconocidos).
   - **Tablas consolidadas coherentes:** si una tabla de síntesis muestra una columna `Count` que suma $n$, listar todas las citas correspondientes (o mapearlas explícitamente por categoría consolidada, evitando mezclar tablas consolidadas en unas RQs con listados 1-a-1 en otra).
4. **Tabla consolidada de indicadores empíricos:**
   - Extraer objetivamente (sin sesgarse con la tesis del usuario) todas las métricas/indicadores usados en los estudios primarios, agrupados por constructo/dimensión con definición operativa, frecuencia ($n$, \%) y citas representativas. Aporta enorme valor metodológico a la revista y fundamenta la operacionalización de variables de la tesis.
5. **Discusión estructurada por cada RQ:**
   - Separar claramente **Sección 5 (Resultados/Síntesis: qué dice la evidencia)** de **Sección 6 (Discusión: qué significa, contradicciones e implicancias)** organizando subsecciones `6.1 Discussion of RQ1` … `6.N Discussion of RQN`, seguidas de implicancias de diseño/práctica, brechas abiertas y *Threats to Validity* (constructo, interna, externa y de conclusión).
6. **Higiene editorial y visual (anti-"tufo a IA" y anti-desbordamientos):**
   - ***Sentence case*:** salvo que la revista exija lo contrario, usar *Sentence case* en el título principal, secciones, subsecciones, subtítulos de tablas y títulos de figuras (evitar *Title Case* / "regla del camello").
   - **Tablas sin desbordamientos:** usar `tabularx` (`\columnwidth` para 1 columna, `\textwidth` para `table*`) + `booktabs` (`\toprule`, `\midrule`, `\bottomrule`; sin líneas verticales ni sombreado si la revista lo prohíbe) + `\raggedright\arraybackslash`.
   - **Flotantes y paginación:** usar `\usepackage{placeins}` + `\FloatBarrier` antes de Conclusiones/Referencias para evitar que tablas anchas floten después de la bibliografía y rompan el conteo `Page X of X`.
   - **Citas compactas:** en `natbib` autor–año, evitar `longnamesfirst` si la revista usa *et al.* desde la primera cita de 3+ autores; escapar `&` en `.bib` fuera de URLs/DOIs.
   - **Texto largo con barras:** evitar cadenas largas unidas por `/` sin espacios (reemplazar por comas para permitir corte de línea).
   - **Figuras vectoriales:** generar con `matplotlib` (`pdf.fonttype=42`, `svg.fonttype='none'`), sin distorsión de `tight_layout()` en diagramas de cajas (usar coordenadas reales con `aspect='equal'`). Exportar `.pdf` (y `.eps` si pide la revista) para LaTeX + `.svg` si lo requiere el docente. Ofrecer paleta en **escala de grises de alto contraste** (con tramados `hatch` y bordes punteados) o paleta accesible para daltonismo, e **inspeccionar visualmente** cada figura y tabla clave renderizada con `pdftoppm`.

---

## 4. Paquete Completo de Envío y Datos Abiertos (Zenodo)

Verificar todos los ítems exigidos por la plataforma de envío (Editorial Manager, ScholarOne, etc.):

1. **Manuscrito principal:** fuentes `.tex`, `.bib`, `.cls`/`.sty`/`.bst`, figuras y PDF compilado (aclarar al usuario que el PDF compilado con la plantilla de autor es el *Preprint submitted*; la maquetación comercial la aplica producción tras aceptar, en etapa de *proofs*).
2. **Highlights (si la revista los pide):** archivo editable separado (`highlights.txt`) verificando cantidad de viñetas y límite exacto de caracteres con espacios.
3. **CRediT Author Statement (si aplica):** usar la nomenclatura oficial exacta (`Data Curation`, `Writing - Original Draft`, `Writing - Review & Editing`, etc.) y colocarlo en archivo separado (`CRediT_author_statement.txt`) si el sistema o el docente lo requiere. *Nota de precisión:* scripts auxiliares de limpieza/verificación de datos corresponden a `Data Curation`; reservar `Software` para desarrollo de herramientas, prototipos o pipelines estadísticos/meta-análisis.
4. **Cover Letter:** carta formal al editor con encaje en *Aims & Scope*, resumen de contribuciones, justificación de extensión (si aplica), *Submission declaration* (originalidad, no envío simultáneo, aprobación de todos los autores) y opción de publicación elegida (p. ej. suscripción \$0).
5. **Declaración de IA generativa:** seguir la plantilla textual exacta de la editorial, declarando **únicamente** las herramientas realmente usadas (p. ej. asistentes LLM, traductores, gestores de notas) y la auditoría humana responsable.
6. **Declaration of Competing Interests / Funding / Vitae:** incluir declaraciones requeridas, recordar al usuario generar el `.docx` oficial con la herramienta de la editorial si aplica, y preparar biografías editables (*Vitae*) dentro del límite de palabras.
7. **Paquete de replicación Open Science (p. ej. Zenodo):**
   - **Incluir únicamente artefactos científicos reproducibles:** `README.md` en inglés, registro de búsquedas (`Plantilla-Busqueda.csv`), tablas de auditoría PRISMA (`deduplicados.csv`, `duplicados_auditoria.csv`, cribado, preprints, sin acceso), extracción (`Plantilla-BD.csv`, `RSL.xlsx`), `bibtex/`, figuras y un script autónomo de verificación **probado en una carpeta temporal limpia**.
   - **Excluir siempre:** PDFs/textos completos de terceros (copyright), guías internas (`AGENTS.md`, notas de curso, borradores de tesis) y scripts internos de orquestación de lotes/agentes.
   - Guiar al usuario (solo el *Corresponding Author* necesita cuenta; se agregan coautores con sus ORCIDs) para obtener el **DOI permanente** (`10.5281/zenodo.XXXXXXX`), insertarlo en *Data availability*, `foundations.bib` (`[dataset]`) y `cover_letter.txt`, y recompilar el PDF final.
