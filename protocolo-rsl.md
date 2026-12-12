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

| BD | Acceso / modo de búsqueda | Reglas aplicadas | Exportación |
|---|---|---|---|
| **Scopus** | *Advanced document search* (`TITLE-ABS-KEY`) | Consultas ya ejecutadas; se conservan tal cual. | `scopus/PG.bib`, `scopus/PD1.bib` … `scopus/PD5.bib` (ya exportados) |
| **Web of Science** | *Advanced Search*, campo `TS=` (título, resumen, *Author Keywords*, *Keywords Plus*) | Operadores en MAYÚSCULAS; comodines `*` **solo fuera de comillas** → los `"... *"` de Scopus se expanden a singular/plural explícitos. | BibTeX, registro completo con abstract → `export/p{x}-wos.bib` |
| **ScienceDirect** | *Advanced Search* por campos | Máx. **8 conectores booleanos por campo**; **sin comodines** (lematiza plurales). Núcleo en `Title, abstract or author-specified keywords` (TAK); complemento en `Find articles with these terms`. Si no cabe, se divide en sub-búsquedas que se unen en la deduplicación. | BibTeX con abstract → `export/p{x}-sd.bib` |
| **IEEE Computer Society Digital Library (CSDL)** | `https://www.computer.org/csdl/search/default` (*Basic Search*; no IEEE Xplore, no *Advanced Search* por filas) | Frases `"..."`, `AND`/`OR`/`NOT` en MAYÚSCULAS y paréntesis; **sin comodines** (stemming automático en palabras sueltas); frases con variantes explícitas. | BibTeX o CSV → `export/p{x}-ieee-results.csv` |

Convención de archivos: `p0` = PG, `p1`–`p5` = PD1–PD5.

**Equivalencia de filtros entre bases:** se replican los filtros que tiene cada consulta de Scopus. PG y PD1–PD4 no tienen filtros en la cadena registrada; PD5 está limitada a 2021–2026, artículos y revisiones, y a las áreas Ingeniería y Ciencias de la Computación.

---

## 3. Consultas por pregunta y base de datos

### PG — Impacto en calidad y eficiencia

**Scopus (ejecutada; resultados en `scopus/PG.bib`)**
```
TITLE-ABS-KEY ( ( textile* OR embroidery OR garment ) AND ( "DST file*" OR "Tajima" OR "embroidery digitiz*" OR "stitch generation" OR "CAD/CAM" ) AND ( metric* OR efficiency OR quality OR optimiz* OR performance ) )
```

**Web of Science**
```
TS=((textile* OR embroidery OR garment) AND ("DST file" OR "DST files" OR Tajima OR "embroidery digitizing" OR "embroidery digitization" OR "stitch generation" OR "CAD/CAM") AND (metric* OR efficiency OR quality OR optimiz* OR performance))
```

**ScienceDirect**
- Title, abstract or author-specified keywords (8 conectores):
  `("DST file" OR Tajima OR "embroidery digitizing" OR "embroidery digitization" OR "stitch generation" OR "CAD CAM") AND (quality OR efficiency OR performance)`
- Find articles with these terms (2 conectores):
  `textile OR embroidery OR garment`
- Nota: por el límite de 8 conectores se omiten `metric` y `optimization`; `quality`, `efficiency` y `performance` cubren el eje de resultados.

**IEEE CSDL**
```
(textile OR embroidery OR garment) AND ("DST file" OR "DST files" OR Tajima OR "embroidery digitizing" OR "embroidery digitization" OR "stitch generation" OR "CAD/CAM") AND (metric OR efficiency OR quality OR optimization OR performance)
```

### PD1 — Herramientas de software, algoritmos y hardware

**Scopus (ejecutada; resultados en `scopus/PD1.bib`)**
```
TITLE-ABS-KEY ( ( "DST file*" OR "Tajima" OR "computerized embroidery" OR "stitch generation" ) AND ( software OR algorithm* OR hardware OR "deep learning" OR "conversational model*" OR "artificial intelligence" OR CAD ) AND ( generat* OR optimiz* OR automat* OR digitiz* ) )
```

**Web of Science**
```
TS=(("DST file" OR "DST files" OR Tajima OR "computerized embroidery" OR "stitch generation") AND (software OR algorithm* OR hardware OR "deep learning" OR "conversational model" OR "conversational models" OR "artificial intelligence" OR CAD) AND (generat* OR optimiz* OR automat* OR digitiz*))
```

**ScienceDirect**
- Title, abstract or author-specified keywords (8 conectores):
  `("DST file" OR Tajima OR "computerized embroidery" OR "stitch generation") AND (software OR algorithm OR hardware OR "deep learning" OR "artificial intelligence")`
- Find articles with these terms (3 conectores):
  `generation OR optimization OR automation OR digitizing`
- Nota: por el límite de conectores se omiten `CAD` y `"conversational model"`.

**IEEE CSDL**
```
("DST file" OR "DST files" OR Tajima OR "computerized embroidery" OR "stitch generation") AND (software OR algorithm OR hardware OR "deep learning" OR "conversational model" OR "conversational models" OR "artificial intelligence" OR CAD) AND (generation OR optimization OR automation OR digitizing OR digitization)
```

### PD2 — KPIs y métricas de calidad

**Scopus (ejecutada; resultados en `scopus/PD2.bib`)**
```
TITLE-ABS-KEY ( ( "DST file*" OR "Tajima" OR "computerized embroidery" OR "machine embroidery" ) AND ( metric* OR KPI* OR "performance indicator*" OR evaluat* OR assessment ) AND ( precision OR accuracy OR efficiency OR "stitch quality" OR "thread break*" ) )
```

**Web of Science**
```
TS=(("DST file" OR "DST files" OR Tajima OR "computerized embroidery" OR "machine embroidery") AND (metric* OR KPI* OR "performance indicator" OR "performance indicators" OR evaluat* OR assessment) AND (precision OR accuracy OR efficiency OR "stitch quality" OR "thread break" OR "thread breaks" OR "thread breakage"))
```

**ScienceDirect**
- Title, abstract or author-specified keywords (8 conectores):
  `("DST file" OR Tajima OR "computerized embroidery" OR "machine embroidery") AND (precision OR accuracy OR efficiency OR "stitch quality" OR "thread breakage")`
- Find articles with these terms (4 conectores):
  `metric OR KPI OR "performance indicator" OR evaluation OR assessment`

**IEEE CSDL**
```
("DST file" OR "DST files" OR Tajima OR "computerized embroidery" OR "machine embroidery") AND (metric OR KPI OR "performance indicator" OR "performance indicators" OR evaluation OR assessment) AND (precision OR accuracy OR efficiency OR "stitch quality" OR "thread break" OR "thread breakage")
```

### PD3 — Contextos de implementación y resultados

**Scopus (ejecutada; resultados en `scopus/PD3.bib`)**
```
TITLE-ABS-KEY ( ( "computerized embroidery" OR "machine embroidery" OR "DST file*" OR "Tajima" ) AND ( "mass production" OR "on-demand" OR customiz* OR personaliz* OR "haute couture" OR bespoke OR "fast fashion" ) AND ( implement* OR result* OR outcome* OR application* OR impact OR "case study" ) )
```

**Web of Science**
```
TS=(("computerized embroidery" OR "machine embroidery" OR "DST file" OR "DST files" OR Tajima) AND ("mass production" OR "on-demand" OR customiz* OR personaliz* OR "haute couture" OR bespoke OR "fast fashion") AND (implement* OR result* OR outcome* OR application* OR impact OR "case study"))
```

**ScienceDirect**
- Title, abstract or author-specified keywords (8 conectores):
  `("computerized embroidery" OR "machine embroidery" OR "DST file" OR Tajima) AND ("mass production" OR "on-demand" OR customization OR personalization OR "haute couture")`
- Find articles with these terms (5 conectores):
  `implementation OR results OR outcome OR application OR impact OR "case study"`
- Nota: se priorizan los tres contextos que nombra la pregunta; se omiten `bespoke` y `"fast fashion"`.

**IEEE CSDL**
```
("computerized embroidery" OR "machine embroidery" OR "DST file" OR "DST files" OR Tajima) AND ("mass production" OR "on-demand" OR customization OR personalization OR "haute couture" OR bespoke OR "fast fashion") AND (implementation OR result OR outcome OR application OR impact OR "case study")
```

### PD4 — Limitaciones de integración e interoperabilidad

**Scopus (ejecutada; resultados en `scopus/PD4.bib`)**
```
TITLE-ABS-KEY ( ( "computerized embroidery" OR "machine embroidery" OR "DST file*" OR "Tajima" ) AND ( interoperab* OR compatib* OR integrat* OR limit* OR barrier* OR challenge* OR bottleneck* ) AND ( machin* OR hardware OR "legacy system*" OR "legacy machin*" ) )
```

**Web of Science**
```
TS=(("computerized embroidery" OR "machine embroidery" OR "DST file" OR "DST files" OR Tajima) AND (interoperab* OR compatib* OR integrat* OR limit* OR barrier* OR challenge* OR bottleneck*) AND (machin* OR hardware OR "legacy system" OR "legacy systems" OR "legacy machine" OR "legacy machines" OR "legacy machinery"))
```

**ScienceDirect**
- Title, abstract or author-specified keywords (8 conectores):
  `("computerized embroidery" OR "machine embroidery" OR "DST file" OR Tajima) AND (interoperability OR compatibility OR integration OR limitation)`
- Find articles with these terms (5 conectores):
  `machine OR hardware OR "legacy system" OR "legacy machine" OR barrier OR bottleneck`
- Nota: en TAK caben 4 términos de limitación; `barrier` y `bottleneck` pasan al campo de texto completo junto al eje de maquinaria. Esto amplía un poco la lógica de Scopus; queda registrado como desviación.

**IEEE CSDL**
```
("computerized embroidery" OR "machine embroidery" OR "DST file" OR "DST files" OR Tajima) AND (interoperability OR compatibility OR integration OR limitation OR barrier OR challenge OR bottleneck) AND (machine OR machinery OR hardware OR "legacy system" OR "legacy systems" OR "legacy machine" OR "legacy machines")
```

### PD5 — IA generativa / modelos conversacionales para instrucciones de máquina

**Scopus (ejecutada; resultados en `scopus/PD5.bib`)**
```
TITLE-ABS-KEY ( ( "DST file*" OR tajima OR embroider* OR knit* OR "G-code" OR "CNC machin*" OR "computer numerical control" OR "CAD model*" OR "parametric CAD" OR "text-to-CAD" OR "machine instruction*" OR "machine code" ) AND ( "large language model*" OR llm OR llms OR "generative AI" OR "generative artificial intelligence" OR "conversational agent*" OR "conversational model*" OR chatgpt OR gpt* ) AND ( generat* OR translat* OR convert* OR synthes* ) ) AND PUBYEAR > 2020 AND PUBYEAR < 2027 AND ( LIMIT-TO ( DOCTYPE , "ar" ) OR LIMIT-TO ( DOCTYPE , "re" ) ) AND ( LIMIT-TO ( SUBJAREA , "ENGI" ) OR LIMIT-TO ( SUBJAREA , "COMP" ) )
```

**Web of Science**
```
TS=(("DST file" OR "DST files" OR Tajima OR embroider* OR knit* OR "G-code" OR "CNC machine" OR "CNC machines" OR "CNC machining" OR "computer numerical control" OR "CAD model" OR "CAD models" OR "parametric CAD" OR "text-to-CAD" OR "machine instruction" OR "machine instructions" OR "machine code") AND ("large language model" OR "large language models" OR LLM OR LLMs OR "generative AI" OR "generative artificial intelligence" OR "conversational agent" OR "conversational agents" OR "conversational model" OR "conversational models" OR ChatGPT OR GPT*) AND (generat* OR translat* OR convert* OR synthes*)) AND PY=(2021-2026) AND DT=(Article OR Review)
```
- Filtro adicional en la UI: *Research Areas* = `Engineering` y `Computer Science` (equivalente a `SUBJAREA ENGI/COMP`).

**ScienceDirect** (la consulta no cabe en 8 conectores; se divide en 3 sub-búsquedas que comparten el campo de texto completo y los filtros, y se unen en la deduplicación)
- **PD5-a**, TAK (8 conectores): `("large language model" OR LLM OR "generative AI" OR ChatGPT OR GPT) AND (embroidery OR knitting OR "DST file" OR Tajima)`
- **PD5-b**, TAK (8 conectores): `("large language model" OR LLM OR "generative AI" OR ChatGPT OR GPT) AND ("G-code" OR CNC OR "CAD model" OR "text-to-CAD")`
- **PD5-c**, TAK (8 conectores): `("conversational agent" OR "conversational model" OR "generative artificial intelligence" OR "large language model" OR LLM) AND ("machine code" OR "machine instruction" OR "parametric CAD" OR "computer numerical control")`
- Find articles with these terms (3 conectores, igual en a/b/c): `generation OR translation OR conversion OR synthesis`
- Year(s): `2021-2026`; Article type: `Research articles`, `Review articles`; Subject areas: `Engineering`, `Computer Science`.
- Exportar como `export/p5-sd-a.bib`, `export/p5-sd-b.bib`, `export/p5-sd-c.bib`.

**IEEE CSDL**
```
("DST file" OR "DST files" OR Tajima OR embroidery OR knitting OR "G-code" OR "CNC machine" OR "CNC machining" OR "computer numerical control" OR "CAD model" OR "parametric CAD" OR "text-to-CAD" OR "machine instruction" OR "machine instructions" OR "machine code") AND ("large language model" OR "large language models" OR LLM OR LLMs OR "generative AI" OR "generative artificial intelligence" OR "conversational agent" OR "conversational model" OR ChatGPT OR GPT) AND (generation OR translation OR conversion OR synthesis)
```
- Filtros laterales: *Publication Year* 2021–2026; *Content Type* = `Journals` (equivalente a artículos/revisiones).

---

## 4. Calibración

- El vocabulario de bordado (`DST`, `Tajima`, `machine embroidery`) es muy específico. En **IEEE CSDL** (corpus de computación) y en **ScienceDirect** es esperable obtener pocos resultados para PG–PD4. Si una consulta da 0 resultados, registrar el 0 en `Plantilla-Busqueda.csv` y no forzar la búsqueda con términos ajenos a la pregunta.
- Registrar para cada `PX × BD`: fecha de ejecución, número de resultados y filtros aplicados.
