# Protocolo RSL

## 1. Preguntas de investigación

PG: ¿Cuál es el impacto de los nuevos instrumentos y aplicaciones tecnológicas en la generación de archivos DST sobre las métricas de calidad y eficiencia productiva en la industria textil, en comparación con los métodos de digitalización tradicionales?

PD1: ¿Qué herramientas de software, algoritmos o hardware se reportan en la literatura científica y técnica actual para la creación y optimización de archivos DST?

PD2:¿Cuáles son los indicadores de rendimiento (KPIs) y métricas de calidad más utilizados para evaluar la precisión y eficiencia de los archivos DST en el proceso de bordado computarizado?

PD3: ¿En qué contextos específicos de la industria textil (producción en masa, personalización bajo demanda, alta costura) se han implementado estas innovaciones y cuáles han sido los resultados?

PD4:¿Cuáles son las principales limitaciones tecnológicas o de interoperabilidad identificadas al integrar nuevos generadores de archivos DST con maquinaria textil preexistente?

PD5 ¿Qué modelos conversacionales o de inteligencia artificial generativa se han empleado para traducir especificaciones de diseño en instrucciones o archivos ejecutables por máquinas de fabricación (como DST, tejido de punto, código G o CAD), transferibles a la generación de archivos DST en la industria textil, y con qué métricas se ha evaluado su precisión frente a la digitalización o programación tradicional?

---

## 2. Bases de datos y reglas de sintaxis

| BD                                               | Acceso / modo de búsqueda                                                                                       | Reglas aplicadas                                                                                                                                                                                                                                                           | Exportación                                                          |
| ------------------------------------------------ | --------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| **Scopus**                                       | _Advanced document search_ (`TITLE-ABS-KEY`)                                                                    | Consultas ya ejecutadas; se conservan tal cual.                                                                                                                                                                                                                            | `bibtex/scopus/{PX}.bib` (ya exportados) |
| **Web of Science**                               | _Advanced Search_, campo `TS=` (título, resumen, _Author Keywords_, _Keywords Plus_)                            | Operadores en MAYÚSCULAS; comodines `*` **solo fuera de comillas** → los `"... *"` de Scopus se expanden a singular/plural explícitos.                                                                                                                                     | BibTeX, registro completo con abstract → `bibtex/wos/{PX}.bib`       |
| **ScienceDirect**                                | _Advanced Search_ por campos                                                                                    | Máx. **8 conectores booleanos por campo**; **sin comodines** (lematiza plurales). Núcleo en `Title, abstract or author-specified keywords` (TAK); complemento en `Find articles with these terms`. Si no cabe, se divide en sub-búsquedas que se unen en la deduplicación. | BibTeX con abstract → `bibtex/sciencedirect/{PX}.bib`                           |
| **IEEE Computer Society Digital Library (CSDL)** | `https://www.computer.org/csdl/search/default` (_Basic Search_; no IEEE Xplore, no _Advanced Search_ por filas) | Frases `"..."`, `AND`/`OR`/`NOT` en MAYÚSCULAS y paréntesis; **sin comodines** (stemming automático en palabras sueltas); frases con variantes explícitas.                                                                                                                 | BibTeX → `bibtex/ieee/{PX}.bib`                        |

Convención de archivos: `bibtex/<bd>/{PX}.bib`, con `{PX}` = `PG`, `PD1` … `PD5` y `<bd>` = `scopus`, `wos`, `sciencedirect` o `ieee`. Las sub-búsquedas llevan sufijo en mayúscula: `PD5-A`, `PD5-B`, `PD5-C`.

**Equivalencia de filtros entre bases:** se replican los filtros que tiene cada consulta de Scopus. PG y PD1–PD4 no tienen filtros en la cadena registrada; PD5 está limitada a 2021–2026, artículos y revisiones, y a las áreas Ingeniería y Ciencias de la Computación.

**Excepción — ScienceDirect (filtros realmente aplicados):** todas las consultas (PG–PD5) se ejecutaron con Year(s) `2023-2027` y solo `Open access`. En PD5 se añadieron además *Article type* = `Research articles`, `Review articles` y *Subject areas* = `Engineering`, `Computer Science`. Estos filtros difieren de los de Scopus (sin límite de años en PG–PD4; 2021–2026 en PD5; sin filtro de acceso abierto). Se documenta como desviación del protocolo.

**Web of Science:** todas las consultas (PG–PD5) se ejecutaron con el filtro *Open Access*, que no se aplicó en Scopus.

**IEEE CSDL:** todas las consultas (PG–PD5) se ejecutaron con _Publication Year_ ≥ 2000 y sin filtro de tipo de contenido (incluye congresos). Los exports de más de 100 registros se descargaron en varias partes (`{PX}-A`, `{PX}-B`, `{PX}-C`) de una misma búsqueda.

---

## 3. Consultas por pregunta y base de datos

### PG — Impacto en calidad y eficiencia

**Scopus (ejecutada; resultados en `bibtex/scopus/PG.bib`)**

```
TITLE-ABS-KEY ( ( textile* OR embroidery OR garment ) AND ( "DST file*" OR "Tajima" OR "embroidery digitiz*" OR "stitch generation" OR "CAD/CAM" ) AND ( metric* OR efficiency OR quality OR optimiz* OR performance ) )
```

- **Filtros aplicados (ejecutada):** ninguno.

**Web of Science**

```
TS=((textile* OR embroidery OR garment) AND ("DST file" OR "DST files" OR Tajima OR "embroidery digitizing" OR "embroidery digitization" OR "stitch generation" OR "CAD/CAM") AND (metric* OR efficiency OR quality OR optimiz* OR performance))
```

- **Filtro aplicado (ejecutada):** *Open Access* (panel de resultados).

**ScienceDirect**

- Title, abstract or author-specified keywords (6 conectores; solo el tema de bordado):
  `embroidery OR embroidered OR "DST file" OR Tajima OR "stitch generation" OR "stitch pattern" OR "stitch path"`
- Find articles with these terms (7 conectores):
  `(textile OR garment OR apparel) AND (quality OR efficiency OR performance OR optimization OR metric)`
- Nota: `"CAD CAM"` no va en el núcleo porque, sin bordado, trae ruido de odontología y manufactura general.
- **Filtros aplicados (ejecutada):** Year(s) `2023-2027`; *Access type* = `Open access`.

**IEEE CSDL**

```
(textile OR embroidery OR garment) AND ("DST file" OR "DST files" OR Tajima OR "embroidery digitizing" OR "embroidery digitization" OR "stitch generation" OR "CAD/CAM") AND (metric OR efficiency OR quality OR optimization OR performance)
```

- **Filtros aplicados (ejecutada):** _Publication Year_ ≥ 2000.

### PD1 — Herramientas de software, algoritmos y hardware

**Scopus (ejecutada; resultados en `bibtex/scopus/PD1.bib`)**

```
TITLE-ABS-KEY ( ( "DST file*" OR "Tajima" OR "computerized embroidery" OR "stitch generation" ) AND ( software OR algorithm* OR hardware OR "deep learning" OR "conversational model*" OR "artificial intelligence" OR CAD ) AND ( generat* OR optimiz* OR automat* OR digitiz* ) )
```

- **Filtros aplicados (ejecutada):** ninguno.

**Web of Science**

```
TS=(("DST file" OR "DST files" OR Tajima OR "computerized embroidery" OR "stitch generation") AND (software OR algorithm* OR hardware OR "deep learning" OR "conversational model" OR "conversational models" OR "artificial intelligence" OR CAD) AND (generat* OR optimiz* OR automat* OR digitiz*))
```

- **Filtro aplicado (ejecutada):** *Open Access* (panel de resultados).

**ScienceDirect**

- Title, abstract or author-specified keywords (6 conectores; solo el tema de bordado):
  `embroidery OR embroidered OR "DST file" OR Tajima OR "stitch generation" OR "stitch pattern" OR "stitch path"`
- Find articles with these terms (8 conectores):
  `(software OR algorithm OR hardware OR "deep learning" OR "artificial intelligence" OR CAD) AND (generation OR optimization OR automation)`
- Nota: `"conversational model"` queda fuera por el límite de conectores; lo cubre PD5.
- **Filtros aplicados (ejecutada):** Year(s) `2023-2027`; *Access type* = `Open access`.

**IEEE CSDL**

```
("DST file" OR "DST files" OR Tajima OR "computerized embroidery" OR "stitch generation") AND (software OR algorithm OR hardware OR "deep learning" OR "conversational model" OR "conversational models" OR "artificial intelligence" OR CAD) AND (generation OR optimization OR automation OR digitizing OR digitization)
```

- **Filtros aplicados (ejecutada):** _Publication Year_ ≥ 2000.

### PD2 — KPIs y métricas de calidad

**Scopus (ejecutada; resultados en `bibtex/scopus/PD2.bib`)**

```
TITLE-ABS-KEY ( ( "DST file*" OR "Tajima" OR "computerized embroidery" OR "machine embroidery" ) AND ( metric* OR KPI* OR "performance indicator*" OR evaluat* OR assessment ) AND ( precision OR accuracy OR efficiency OR "stitch quality" OR "thread break*" ) )
```

- **Filtros aplicados (ejecutada):** ninguno.

**Web of Science**

```
TS=(("DST file" OR "DST files" OR Tajima OR "computerized embroidery" OR "machine embroidery") AND (metric* OR KPI* OR "performance indicator" OR "performance indicators" OR evaluat* OR assessment) AND (precision OR accuracy OR efficiency OR "stitch quality" OR "thread break" OR "thread breaks" OR "thread breakage"))
```

- **Filtro aplicado (ejecutada):** *Open Access* (panel de resultados).

**ScienceDirect**

- Title, abstract or author-specified keywords (6 conectores; solo el tema de bordado):
  `embroidery OR embroidered OR "DST file" OR Tajima OR "stitch generation" OR "stitch pattern" OR "stitch path"`
- Find articles with these terms (8 conectores):
  `(metric OR KPI OR evaluation OR assessment) AND (precision OR accuracy OR efficiency OR "stitch quality" OR "thread breakage")`
- Nota: `"performance indicator"` queda fuera por el límite de conectores (`KPI` lo cubre).
- **Filtros aplicados (ejecutada):** Year(s) `2023-2027`; *Access type* = `Open access`.

**IEEE CSDL**

```
("DST file" OR "DST files" OR Tajima OR "computerized embroidery" OR "machine embroidery") AND (metric OR KPI OR "performance indicator" OR "performance indicators" OR evaluation OR assessment) AND (precision OR accuracy OR efficiency OR "stitch quality" OR "thread break" OR "thread breakage")
```

- **Filtros aplicados (ejecutada):** _Publication Year_ ≥ 2000.

### PD3 — Contextos de implementación y resultados

**Scopus (ejecutada; resultados en `bibtex/scopus/PD3.bib`)**

```
TITLE-ABS-KEY ( ( "computerized embroidery" OR "machine embroidery" OR "DST file*" OR "Tajima" ) AND ( "mass production" OR "on-demand" OR customiz* OR personaliz* OR "haute couture" OR bespoke OR "fast fashion" ) AND ( implement* OR result* OR outcome* OR application* OR impact OR "case study" ) )
```

- **Filtros aplicados (ejecutada):** ninguno.

**Web of Science**

```
TS=(("computerized embroidery" OR "machine embroidery" OR "DST file" OR "DST files" OR Tajima) AND ("mass production" OR "on-demand" OR customiz* OR personaliz* OR "haute couture" OR bespoke OR "fast fashion") AND (implement* OR result* OR outcome* OR application* OR impact OR "case study"))
```

- **Filtro aplicado (ejecutada):** *Open Access* (panel de resultados).

**ScienceDirect**

- Title, abstract or author-specified keywords (6 conectores; solo el tema de bordado):
  `embroidery OR embroidered OR "DST file" OR Tajima OR "stitch generation" OR "stitch pattern" OR "stitch path"`
- Find articles with these terms (7 conectores):
  `"mass production" OR "mass customization" OR "on-demand" OR customization OR personalization OR "haute couture" OR bespoke OR "fast fashion"`
- Nota: se omite el eje de resultados (`implementation`, `results`, `impact`…): en texto completo casi todos los artículos lo cumplen y solo ocupaba conectores. Se recuperan `bespoke` y `"fast fashion"`.
- **Filtros aplicados (ejecutada):** Year(s) `2023-2027`; *Access type* = `Open access`.

**IEEE CSDL**

```
("computerized embroidery" OR "machine embroidery" OR "DST file" OR "DST files" OR Tajima) AND ("mass production" OR "on-demand" OR customization OR personalization OR "haute couture" OR bespoke OR "fast fashion") AND (implementation OR result OR outcome OR application OR impact OR "case study")
```

- **Filtros aplicados (ejecutada):** _Publication Year_ ≥ 2000.

### PD4 — Limitaciones de integración e interoperabilidad

**Scopus (ejecutada; resultados en `bibtex/scopus/PD4.bib`)**

```
TITLE-ABS-KEY ( ( "computerized embroidery" OR "machine embroidery" OR "DST file*" OR "Tajima" ) AND ( interoperab* OR compatib* OR integrat* OR limit* OR barrier* OR challenge* OR bottleneck* ) AND ( machin* OR hardware OR "legacy system*" OR "legacy machin*" ) )
```

- **Filtros aplicados (ejecutada):** ninguno.

**Web of Science**

```
TS=(("computerized embroidery" OR "machine embroidery" OR "DST file" OR "DST files" OR Tajima) AND (interoperab* OR compatib* OR integrat* OR limit* OR barrier* OR challenge* OR bottleneck*) AND (machin* OR hardware OR "legacy system" OR "legacy systems" OR "legacy machine" OR "legacy machines" OR "legacy machinery"))
```

- **Filtro aplicado (ejecutada):** *Open Access* (panel de resultados).

**ScienceDirect**

- Title, abstract or author-specified keywords (6 conectores; solo el tema de bordado):
  `embroidery OR embroidered OR "DST file" OR Tajima OR "stitch generation" OR "stitch pattern" OR "stitch path"`
- Find articles with these terms (7 conectores):
  `interoperability OR compatibility OR integration OR limitation OR barrier OR challenge OR bottleneck OR "file format"`
- Nota: se omite el eje de maquinaria (`machine`, `hardware`, `legacy`…) porque cualquier artículo de bordado por máquina lo cumple. Se añade `"file format"`, que apunta a la interoperabilidad del formato DST.
- **Filtros aplicados (ejecutada):** Year(s) `2023-2027`; *Access type* = `Open access`.

**IEEE CSDL**

```
("computerized embroidery" OR "machine embroidery" OR "DST file" OR "DST files" OR Tajima) AND (interoperability OR compatibility OR integration OR limitation OR barrier OR challenge OR bottleneck) AND (machine OR machinery OR hardware OR "legacy system" OR "legacy systems" OR "legacy machine" OR "legacy machines")
```

- **Filtros aplicados (ejecutada):** _Publication Year_ ≥ 2000.

### PD5 — IA generativa / modelos conversacionales para instrucciones de máquina

**Scopus (ejecutada; resultados en `bibtex/scopus/PD5.bib`)**

```
TITLE-ABS-KEY ( ( "DST file*" OR tajima OR embroider* OR knit* OR "G-code" OR "CNC machin*" OR "computer numerical control" OR "CAD model*" OR "parametric CAD" OR "text-to-CAD" OR "machine instruction*" OR "machine code" ) AND ( "large language model*" OR llm OR llms OR "generative AI" OR "generative artificial intelligence" OR "conversational agent*" OR "conversational model*" OR chatgpt OR gpt* ) AND ( generat* OR translat* OR convert* OR synthes* ) ) AND PUBYEAR > 2020 AND PUBYEAR < 2027 AND ( LIMIT-TO ( DOCTYPE , "ar" ) OR LIMIT-TO ( DOCTYPE , "re" ) ) AND ( LIMIT-TO ( SUBJAREA , "ENGI" ) OR LIMIT-TO ( SUBJAREA , "COMP" ) )
```

- **Filtros aplicados (ejecutada):** años 2021–2026, artículos y revisiones, áreas ENGI y COMP (incluidos en la query).

**Web of Science**

```
TS=(("DST file" OR "DST files" OR Tajima OR embroider* OR knit* OR "G-code" OR "CNC machine" OR "CNC machines" OR "CNC machining" OR "computer numerical control" OR "CAD model" OR "CAD models" OR "parametric CAD" OR "text-to-CAD" OR "machine instruction" OR "machine instructions" OR "machine code") AND ("large language model" OR "large language models" OR LLM OR LLMs OR "generative AI" OR "generative artificial intelligence" OR "conversational agent" OR "conversational agents" OR "conversational model" OR "conversational models" OR ChatGPT OR GPT*) AND (generat* OR translat* OR convert* OR synthes*)) AND PY=(2021-2026) AND DT=(Article OR Review)
```

- **Filtros aplicados (ejecutada):** *Open Access* (panel de resultados); _Research Areas_ = `Engineering` y `Computer Science` (equivalente a `SUBJAREA ENGI/COMP`); `PY=(2021-2026)` y `DT=(Article OR Review)` dentro de la query.

**ScienceDirect** (ejecutada en 3 sub-búsquedas, porque la consulta no cabe en 8 conectores; comparten el campo de texto completo y los filtros, y se unen en la deduplicación)

- **PD5-a** (0 resultados; sin archivo exportado), TAK (8 conectores): `("large language model" OR LLM OR "generative AI" OR ChatGPT OR GPT) AND (embroidery OR knitting OR "DST file" OR Tajima)`
- **PD5-b**, TAK (8 conectores): `("large language model" OR LLM OR "generative AI" OR ChatGPT OR GPT) AND ("G-code" OR CNC OR "CAD model" OR "text-to-CAD")`
- **PD5-c**, TAK (8 conectores): `("conversational agent" OR "conversational model" OR "generative artificial intelligence" OR "large language model" OR LLM) AND ("machine code" OR "machine instruction" OR "parametric CAD" OR "computer numerical control")`
- Find articles with these terms (3 conectores, igual en a/b/c): `generation OR translation OR conversion OR synthesis`
- **Filtros aplicados (ejecutada):** Year(s) `2023-2027`; *Access type* = `Open access`; *Article type* = `Research articles`, `Review articles`; *Subject areas* = `Engineering`, `Computer Science`.
- Exportado como `bibtex/sciencedirect/PD5-B.bib` y `PD5-C.bib` (PD5-A no tuvo resultados).

**IEEE CSDL**

```
("DST file" OR "DST files" OR Tajima OR embroidery OR knitting OR "G-code" OR "CNC machine" OR "CNC machining" OR "computer numerical control" OR "CAD model" OR "parametric CAD" OR "text-to-CAD" OR "machine instruction" OR "machine instructions" OR "machine code") AND ("large language model" OR "large language models" OR LLM OR LLMs OR "generative AI" OR "generative artificial intelligence" OR "conversational agent" OR "conversational model" OR ChatGPT OR GPT) AND (generation OR translation OR conversion OR synthesis)
```

- **Filtros aplicados (ejecutada):** _Publication Year_ ≥ 2000.

---

## 4. Calibración

- El vocabulario de bordado (`DST`, `Tajima`, `machine embroidery`) es muy específico. En **IEEE CSDL** (corpus de computación) y en **ScienceDirect** es esperable obtener pocos resultados para PG–PD4. Si una consulta da 0 resultados, registrar el 0 en `Plantilla-Busqueda.csv` y no forzar la búsqueda con términos ajenos a la pregunta.
- **ScienceDirect (ampliación):** con el núcleo anterior (frases exactas de bordado + eje de la pregunta, ambos en título/resumen/palabras clave) se obtenía 1 resultado por pregunta y 0 en PD3. Por eso se amplió: el campo TAK lleva solo el tema de bordado (`embroidery`/`embroidered` en lugar de frases compuestas) y el eje propio de cada pregunta pasa a `Find articles with these terms` (texto completo). Son consultas más sensibles que las de Scopus, y el cribado por título y resumen absorbe el ruido extra (p. ej., sensores y antenas bordados en *e-textiles*).
- Registrar para cada `PX × BD`: fecha de ejecución, número de resultados y filtros aplicados.

---

## 5. Consolidación de resultados por pregunta

- Script: `scripts/01_concatenar_bibtex.py` (ejecutar con `python3 scripts/01_concatenar_bibtex.py` desde la raíz).
- Entrada: `bibtex/{scopus,wos,sciencedirect,ieee}/{PX}*.bib`. En IEEE CSDL se usa el `.bib` exportado. El CSV homónimo (`bibtex/ieee/{PX}*.csv`) solo sirve para verificar que el `.bib` corresponde a la misma búsqueda (el script avisa si coinciden menos del 80 % de los títulos). Si faltara el `.bib`, el CSV se convierte a BibTeX.
- Salida: `bibtex/PG.bib`, `bibtex/PD1.bib` … `bibtex/PD5.bib`, una por pregunta, con todas las bases concatenadas y **sin deduplicar** (la deduplicación se hace en el cribado). Cada bloque va precedido de un comentario `% ===== Fuente: ... =====`.
- Normalización mínima de claves de cita, para que ningún lector BibTeX descarte entradas:
  - CSDL exporta algunas entradas sin clave (`@INPROCEEDINGS {,`); se les asigna `ieee_{archivo}_{posición}` (p. ej., `ieee_PD1_A_007`).
  - Los espacios en las claves pasan a `_` (Scopus genera claves con espacios).
  - Las claves repetidas reciben sufijo `_2`, `_3`…

---

## 6. Volcado a `Plantilla-BD.csv`

- Script: `scripts/02_bib_a_plantilla_bd.py` (ejecutar con `python3 scripts/02_bib_a_plantilla_bd.py` desde la raíz, después de `01_concatenar_bibtex.py`).
- Entrada: `bibtex/PG.bib` … `bibtex/PD5.bib`. Las columnas se toman de `templates/Plantilla-BD.csv`.
- Salida: `Plantilla-BD.csv` en la raíz, con una fila por entrada BibTeX y **sin deduplicar**. Al final se añaden dos columnas de trazabilidad: `Pregunta (origen)` y `Clave BibTeX`.
- Campos que se llenan desde el `.bib`: N°, año, URL (DOI como `https://doi.org/…`, o la URL del registro si no hay DOI), base de datos, título, acceso abierto, resumen, revista o congreso, y autores separados por `;`.
- Acceso abierto: `Si` en WoS y ScienceDirect (búsquedas ejecutadas con filtro Open Access); en Scopus, según el campo `note`; en IEEE CSDL queda vacío porque el export no lo informa.
- El resto de columnas (traducciones, PDF, Scimago, país, extracción a texto completo, P1–P5) queda vacío para los pasos posteriores.
- Protección: si `Plantilla-BD.csv` ya existe, el script no lo sobrescribe, porque puede tener ediciones manuales. Para regenerarlo desde cero se usa `--forzar`.

---

## 7. Registro de búsquedas en `Plantilla-Busqueda.csv`

- Script: `scripts/03_registrar_busquedas.py` (ejecutar con `python3 scripts/03_registrar_busquedas.py` desde la raíz).
- Columnas: las de `templates/Plantilla-Busqueda.csv`, con una fila por búsqueda ejecutada (`PX × BD`, 26 en total).
- Query y filtro: se leen de la sección 3 de este protocolo (bloque de código o campos de ScienceDirect, y la línea "Filtros aplicados (ejecutada)").
- Total de resultados: entradas contadas en `bibtex/<bd>/{PX}*.bib`. En IEEE CSDL, las partes `-A/-B/-C` de un mismo export se suman en una sola fila. En ScienceDirect PD5, cada sub-búsqueda (`PD5-A/B/C`) tiene su propia fila; PD5-A queda con 0.
- Fecha de búsqueda: fecha de modificación del archivo exportado (aproximación a la fecha de descarga; corregir a mano si difiere).

---

## 8. Deduplicación de `Plantilla-BD.csv`

- Script: `scripts/04_deduplicar_plantilla_bd.py` (ejecutar con `python3 scripts/04_deduplicar_plantilla_bd.py` desde la raíz, después de `02_bib_a_plantilla_bd.py`).
- Detección determinista en dos pasadas: (1) DOI normalizado exacto; (2) título normalizado exacto (sin mayúsculas, acentos ni puntuación) con año compatible (diferencia ≤ 1 o año vacío).
- Registro conservado en cada grupo: el que aporta más datos (más columnas llenas; en empate, más caracteres; luego el N° más bajo). Sus campos vacíos se completan con los de los duplicados, y `Pregunta (origen)` y `Clave BibTeX` reúnen los valores de todo el grupo (p. ej., `PG; PD1; PD4`).
- Salidas: `Plantilla-BD.csv` deduplicado y renumerado; `cribado/Plantilla-BD_antes_dedup.csv` (copia original, que no se sobrescribe si ya existe); `cribado/duplicados_auditoria.csv` (cada registro eliminado, con el conservado, el criterio y la comparación de columnas llenas; los N° se refieren a la copia original).
- Resultado: 1436 registros → 645 duplicados eliminados (620 por DOI, 25 por título + año) → **791 registros únicos**.
- Para regenerar desde cero: borrar `cribado/Plantilla-BD_antes_dedup.csv`, ejecutar `02_bib_a_plantilla_bd.py --forzar` y luego este script.

---

## 9. Preparación de lotes para cribado por título

- Script: `scripts/05_preparar_lotes_titulo.py` (ejecutar con `python3 scripts/05_preparar_lotes_titulo.py` desde la raíz, después de `04_deduplicar_plantilla_bd.py`).
- Entrada: `Plantilla-BD.csv` (791 registros únicos). No modifica `Plantilla-BD.csv`.
- Columnas exportadas a cada lote: `N°`, `Título original`, `Revista`, `Año de la publicación` y `Pregunta (origen)` (**sin resúmenes**, para evitar sesgos en la fase de título).
- Salidas: `cribado/lotes_entrada/lote_01.csv` … `lote_27.csv` (lotes contiguos de 30 registros: 26 lotes de 30 y 1 lote final de 11) y creación del directorio `cribado/lotes_salida/` para las decisiones de los evaluadores.

---

## 10. Consolidación y validación del cribado por título

- Script: `scripts/06_consolidar_cribado_titulo.py` (ejecutar con `python3 scripts/06_consolidar_cribado_titulo.py` desde la raíz, una vez completados todos los archivos en `cribado/lotes_salida/`).
- Entradas: `cribado/lotes_entrada/lote_XX.csv` y `cribado/lotes_salida/lote_XX.csv` (columnas requeridas: `N°`, `Título original`, `Decisión`, `Justificación`).
- Validaciones automáticas por lote: existencia de archivo de salida, correspondencia exacta 1:1 de `N°` entre entrada y salida (sin faltantes, extras ni duplicados), valores permitidos en `Decisión` (`INCLUIR`, `EXCLUIR` o `DUDA`) y justificación no vacía (con aviso si excede 15 palabras). Si falla algún lote, aborta sin sobreescribir el consolidado.
- Salida: `cribado/cribado_titulo.csv` (791 registros ordenados por `N°` con metadatos de entrada, `Lote`, `Decisión` y `Justificación`).
- Resultado (27/27 lotes válidos): **65 `INCLUIR`** (8,2 %), **128 `DUDA`** (16,2 %) y **598 `EXCLUIR`** (75,6 %). Por `Pregunta (origen)` (los registros compartidos cuentan en cada pregunta): `PG` (6 / 67 / 104), `PD1` (12 / 26 / 285), `PD2` (3 / 19 / 244), `PD3` (9 / 22 / 139), `PD4` (16 / 41 / 218), `PD5` (35 / 34 / 60). Los 128 registros `DUDA` pasan a cribado por resumen.

---

## 11. Traducción automática de resúmenes con AWS Translate

- Script: `scripts/07_traducir_resumenes_aws.py` (ejecutar con `uv run --with boto3 python3 scripts/07_traducir_resumenes_aws.py` desde la raíz).
- Credenciales: leídas desde `.env` (`aws_access_key_id`, `aws_secret_access_key`, región por defecto `us-east-1`).
- Terminología personalizada: registra/actualiza `rsl-bordado-es` en AWS Translate (`DST`, `archivo DST`, `Tajima`, `puntada satén`, `trayectoria de puntada`, `generación de puntadas`, `digitalización de bordados`, `bordado computarizado`, `bordado a máquina`, `rotura de hilo`, `código G`, `CAD/CAM`, `LLM`).
- Ejecución: traduce en lotes de 50 registros con guardado incremental en la columna `Resumen Traducido (Si corresponde)` de `Plantilla-BD.csv` (780 resúmenes traducidos, 0 errores; los 11 restantes no tenían resumen en origen).

---

## 12. Traducción automática de títulos con AWS Translate

- Script: `scripts/08_traducir_titulos_aws.py` (ejecutar con `uv run --with boto3 python3 scripts/08_traducir_titulos_aws.py` desde la raíz).
- Credenciales y terminología: reutiliza `.env` y la terminología `rsl-bordado-es` registrada en AWS Translate.
- Ejecución: usa `SourceLanguageCode="auto"` y `TargetLanguageCode="es"` en lotes de 50 registros con guardado incremental en `Título Original traducido (Si corresponde - o sea corresponde si esta en otro idioma)` de `Plantilla-BD.csv` (omitiendo los que ya estuvieran en español). Resultado: **791 títulos traducidos**, 0 ya en español, 0 errores.

---

## 13. Enriquecimiento de cuartiles y países desde Scimago

- Script: `scripts/09_enriquecer_scimago.py` (ejecutar con `python3 scripts/09_enriquecer_scimago.py` desde la raíz).
- Fuente: `~/Descargas/scimagojr 2025.csv`, excluyendo actas de conferencias/congresos y cruzando por título normalizado (con decodificación HTML y variantes bilingües `/`).
- Salidas: actualiza `País de la Revista (scimago)`, `URL Solo Revista` y `Q(Scimago)` en `Plantilla-BD.csv`, y exporta las revistas únicas sin coincidencia a `cribado/revistas_sin_scimago.csv`.

---

## 14. Extracción a texto completo por lotes (125 artículos)

- Scripts: `scripts/12_preparar_lotes_extraccion.py` (empaqueta los 125 Markdown de `articulos_txt/` en 16 lotes de 8 artículos en `cribado/lotes_extraccion_entrada/`) y `scripts/13_consolidar_extraccion.py` (valida 1:1 los `N°` y contenido no vacío en `cribado/lotes_extraccion_salida/` y consolida en `Plantilla-BD.csv`).
- Columnas extraídas: `Objetivos` (general y específicos), `Participantes (Población o sujetos de investigación)`, `Técnicas / Instrumentos`, `Conclusiones` y `P1`–`P5` (colocando `No aplica` cuando el estudio no aporta evidencia).
- Resultado (16/16 lotes válidos, 125 artículos): `P1` = 49 con evidencia (76 `No aplica`), `P2` = 43 (82), `P3` = 65 (60), `P4` = 44 (81), `P5` = 53 (72).

---

## 15. Enriquecimiento de Acceso Abierto, enlaces PDF, país, tipo y análisis del resumen

- Scripts: `scripts/14_enriquecer_oa_y_enlaces_pdf.py` (consulta OpenAlex para `Acceso Abierto (Si - No)` y `Enlace Original (pdf)`) y `scripts/15_consolidar_metadatos_y_analisis.py` (valida 1:1 los 16 lotes de `cribado/lotes_metadatos_salida/` y consolida `País donde se desarrollo la investigación`, `Tipo de investigación`, `Análisis del resumen` e `Incluido por Resumen (Si - No)` en `Plantilla-BD.csv`).
- Resultado sobre los **114 incluidos** (`Incluido para el análisis = Si`): `Acceso Abierto` 114/114, `País` 114/114, `Tipo de investigación` 114/114 (`Desarrollo tecnológico` 65, `Experimental` 31, `Revisión de literatura` 8, `Estudio de caso` 5, `Descriptiva / Exploratoria` 3, `Mixta` 2), `Análisis del resumen` 114/114, `Incluido por Resumen` 114/114 (`Si`), `Enlace Original (pdf)` 88/114.

---

## 16. Exportación de BibTeX global de artículos incluidos

- Script: `scripts/16_generar_bib_incluidos.py` (ejecutar con `python3 scripts/16_generar_bib_incluidos.py` desde la raíz).
- Salida: `bibtex/todos_los_articulos.bib` con las **111 entradas BibTeX** (114 antes de excluir los 3 sin DOI con el script 22) correspondientes a los registros con `Incluido para el análisis SI/NO) = Si` en `Plantilla-BD.csv` (0 faltantes).

---

## 17. Manuscrito en LaTeX, figuras vectoriales y paquete editorial

- Revista objetivo: *Visual Computing for Industry, Biomedicine, and Art* (Springer Open, revisión *single-anonymous*; normas en `guide-authors.md` y plantilla oficial `sn-jnl.cls` v3.1 en `manuscrito/`).
- Scripts reproducibles:
  - `scripts/17_preparar_datos_manuscrito.py`: verifica emparejamiento 1:1 de los incluidos (111 tras el script 22) con `manuscrito/references.bib`, genera `manuscrito/datos/estadisticas_rsl.json` y los paquetes de síntesis `rq1.md`–`rq5.md` e `indicadores_corpus.md`.
  - `scripts/18_generar_figuras.py`: genera las 3 figuras vectoriales en blanco y negro (`.svg` y `.pdf`, 170 mm) en `manuscrito/figuras/` (`fig1_prisma`, `fig2_temporal_cuartiles`, `fig3_coocurrencia_paises`).
  - `scripts/19_ensamblar_manuscrito.py`: ensambla el manuscrito único `manuscrito/manuscript.tex` (sin `\input{...}`, `referee` + `lineno`, *Sentence case*, tablas sin color/sombreado, 15 indicadores empíricos consolidados y *Declarations*).
    Tras el ensamblado, `manuscript.tex` se edita directamente; el script ya no lo sobrescribe salvo con `--forzar`.
  - `scripts/20_normalizar_referencias.py` (ejecutar después del 17; idempotente; también pasa las claves a ASCII, mueve `journal` → `booktitle` en actas y sustituye los títulos chinos entre corchetes por "(in Chinese)", reproduciendo las ediciones manuales previas): deja en `manuscrito/references.bib` solo campos bibliográficos (elimina `note` con "Cited by" y avisos de acceso abierto de Scopus, afiliaciones, palabras clave, ISSN), normaliza `doi` sin prefijo `https://doi.org/`, elimina `url` cuando hay DOI, pone la URL oficial (CEUR-WS, OpenReview) a las 3 entradas sin DOI, corrige editores en formato Scopus y el título en mayúsculas de `Wdowik202527`, añade ubicación a las editoriales de actas (evita `???`) y protege con llaves siglas y nombres propios de los títulos.
    Verificación de DOI (2026-12-13): los 111 DOI resuelven en doi.org y coinciden con el título (Crossref; los 3 de *Journal of Silk* están registrados en ISTIC/Wanfang). Sin DOI tras buscar en Crossref, DataCite, OpenAlex y DBLP: `Zasornova202493` (CEUR-WS no asigna DOI), `Govindarajan2026` y `Ataei2026` (TMLR publica en OpenReview sin DOI; solo existe el DOI del preprint de arXiv: 10.48550/arXiv.2507.09792 y 10.48550/arXiv.2604.24479).
  - `scripts/21_generar_archivos_adicionales.py` (`uv run --with openpyxl python3 scripts/21_generar_archivos_adicionales.py`): genera en `manuscrito/archivos_adicionales/` los Additional files 1–4 (checklist PRISMA 2020, estrategias de búsqueda, registro de cribado y selección de los 791 registros, extracción de los 125 textos completos), cada uno con hoja README y diccionario de datos, y comprueba que los conteos coinciden con el embudo PRISMA. No incluye resúmenes (derechos de autor de las editoriales). Los textos libres se publican en español, tal como se registraron.
  - `scripts/22_excluir_referencias_sin_doi.py` (decisión de los autores, 2026-12-13): marca `Incluido por Resumen` = `No` e `Incluido para el análisis` = `No` en `Plantilla-BD.csv` para los 3 incluidos sin DOI (N° 574 `Zasornova202493`, 692 `Govindarajan2026`, 697 `Ataei2026`). Es un criterio añadido después de la evaluación a texto completo y se declara como enmienda en el manuscrito (sección 3.3) y en la checklist PRISMA (ítem 24c). Resultado: **111 incluidos** (14 excluidos a texto completo: 11 sin evidencia + 3 sin DOI). Orden de regeneración: 22 → 16 → 17 → 20 → 18 → 23 → 21.
  - `scripts/23_traducir_archivos_adicionales_aws.py` (`uv run --with boto3 ...`): traduce al inglés con AWS Translate (es → en, terminología `rsl-bordado-en` y una corrección posterior fija de "tejido" → *fabric*/*weaving*) los textos libres de los Additional files 3 y 4. Usa una caché reanudable en `manuscrito/datos/traducciones_en.json` (1811 textos, ~296 000 caracteres) y no modifica `Plantilla-BD.csv`. El script 21 usa la caché si existe.
  - `scripts/24_preparar_articulos_incluidos.py`: crea `articulos_incluidos/` (en `.gitignore`) con enlaces duros a los 111 PDF incluidos (para NotebookLM) y `articulos_incluidos.bib` para Zotero: claves y metadatos de `manuscrito/references.bib`, `abstract` y `keywords` de `bibtex/todos_los_articulos.bib`, y `file` con la ruta absoluta del PDF para que Zotero lo adjunte.
  - `scripts/25_empaquetar_zenodo.py`: genera `zenodo/rsl_dst_replication_package_v1.zip` (en `.gitignore`; 107 archivos, ~1,2 MB; Zenodo admite 100 archivos por registro, por eso se sube un solo zip). Contiene README en inglés, protocolo, registro de búsquedas, `Plantilla-BD.csv` sin las columnas de resumen, auditorías, salidas de los lotes de los agentes, Additional files 1–4, estadísticas, figuras, `.bib`, scripts y `reproduce/reproduce_prisma_counts.py` (biblioteca estándar; recalcula el embudo PRISMA y se probó en una carpeta limpia: 10/10 conteos coinciden). Excluye resúmenes, exports crudos, PDF, textos completos, el script 19 (contiene el borrador inédito del manuscrito) y `.env`; el README enlaza el repositorio de GitHub (https://github.com/CarlosDzU/rsl-dst-embroidery-review); sustituye las rutas locales por `<local-downloads>/`. DOI reservado: **10.5281/zenodo.25161933**, citado en *Availability of data and materials* (`diaz2026dataset` en `foundations.bib`) y en la carta.
  - `scripts/26_filtro_git_sin_resumenes.py` (2026-12-13): filtro *clean* de git declarado en `.gitattributes` para `Plantilla-BD.csv` y `cribado/Plantilla-BD_antes_dedup.csv`: en disco se conservan los resúmenes, pero el repositorio solo guarda las columnas restantes. Con la misma función (`--blob-callback`) y `git filter-repo` se reescribió el historial para publicarlo en GitHub: se eliminaron de todos los commits los PDF, los Markdown de texto completo, `bibtex/`, los lotes de entrada de extracción (contenían texto completo), `guide-authors.md`, la plantilla de Springer, el manuscrito, la carta, las secciones y el script 19 (contienen el texto inédito), las rutas locales (`/home/<usuario>/` → `~/`) y el correo del autor (→ dirección *noreply* de GitHub). Respaldo del historial original fuera del repositorio.
  - `scripts/18_generar_figuras.py` calcula el desglose de los 68 no recuperados desde `cribado/estado_descarga_pdfs.csv` (32 sin acceso, 28 sin DOI 2000–2009, 5 bloqueados, 3 con DOI/sitio caído); antes estaba escrito a mano como 31/28/9.
- Compilación y auditoría: `manuscrito/manuscript.pdf` compilado localmente con TinyTeX (`pdflatex` + `bibtex`, `EXIT CODE 0`, 0 errores, 0 `Overfull \hbox`, **111/111 estudios primarios citados** (tras el script 22) + 3 metodológicos) y carta al editor en `manuscrito/cover_letter.txt`.

---

## 14. Renombrado de los PDF descargados

- Script: `scripts/10_renombrar_pdfs.py` (desde la raíz). Sin argumentos hace una simulación; `--aplicar` renombra; `--revertir` restaura los nombres anteriores usando el índice.
- Entrada: `articulos_pdf/NNN - Título.pdf`, donde `NNN` es el N° del artículo en `Plantilla-BD.csv`.
- Salida: `articulos_pdf/XXX__titulo_en_snake_case.pdf`, con numeración correlativa según el orden de N° (al menos dos dígitos; con 125 archivos son tres: `001`…`125`). El título sale de `Título original` de `Plantilla-BD.csv`, sin acentos ni signos y recortado a 100 caracteres.
- Trazabilidad: `articulos_pdf/indice_pdfs.csv` relaciona cada número nuevo con su N° de `Plantilla-BD.csv`, el nombre anterior y el título completo. Si el índice ya existe, el script no vuelve a renombrar.

---

## 15. Conversión de los PDF a Markdown

- Script: `scripts/11_pdf_a_markdown.py`. Ejecutar desde la raíz con `uv run --with pymupdf4llm python3 scripts/11_pdf_a_markdown.py` (pymupdf4llm, modo `pymupdf_rag`, sin instalar nada en el sistema).
- Entrada: `articulos_pdf/XXX__titulo.pdf`. Salida: `articulos_txt/XXX__titulo.md`, con el mismo nombre.
- Solo texto: las imágenes se ignoran (ni base64 ni archivos). Encabezados, listas y tablas se conservan como Markdown.
- Cada `.md` empieza con una cabecera de trazabilidad (archivo, número y N° de `Plantilla-BD.csv`, desde `articulos_pdf/indice_pdfs.csv`) y el título.
- Se recorta la sección final de referencias (último encabezado *References*/*Bibliography*/*Referencias* en la segunda mitad del texto) y se deja la marca `*[Sección de referencias omitida]*`. Con `--con-referencias` se conserva.
- No reconvierte los `.md` existentes salvo con `--forzar`. Los PDF con menos de 1500 caracteres de texto se marcan como posibles escaneados (no se hace OCR).
- Reporte: `articulos_txt/conversion_reporte.csv` (estado, páginas, caracteres y si se recortaron referencias).
