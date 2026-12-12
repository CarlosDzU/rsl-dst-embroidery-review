# RSL

|                          |                                              |                                                          |
| ------------------------ | -------------------------------------------- | -------------------------------------------------------- |
| Fase                     | Enfoque                                      | Resultado esperado                                       |
| 1️⃣ Planificación         | Formular y registrar la pregunta y protocolo | Pregunta principal + subpreguntas + protocolo registrado |
| 2️⃣ Búsqueda              | Obtener literatura exhaustiva y reproducible | Conjunto inicial de artículos (sin duplicados)           |
| 3️⃣ Cribado               | Seleccionar estudios relevantes              | Lista final de artículos incluidos                       |
| 4️⃣ Evaluación de calidad | Determinar validez y nivel de evidencia      | Clasificación metodológica (Alta, Media, Baja)           |
| 5️⃣ Extracción            | Convertir artículos en datos comparables     | Tabla maestra de extracción                              |
| 6️⃣ Síntesis              | Integrar resultados en patrones y narrativas | Síntesis cuali/cuanti validada                           |
| 7️⃣ Reporte               | Redactar y preparar el artículo PRISMA       | Manuscrito final listo para envío                        |

## ✅ **CHECKLIST MAESTRO**

|     |      |                                                    |        |
| --- | ---- | -------------------------------------------------- | ------ |
| Nº  | Fase | Tarea                                              | Estado |
| 1   | F1   | Definir pregunta principal (PICO/PICo/SPIDER)      | ☐      |
| 2   | F1   | Generar subpreguntas derivadas                     | ☐      |
| 3   | F1   | Validar coherencia entre preguntas                 | ☐      |
| 4   | F1   | Definir objetivos y justificación                  | ☐      |
| 5   | F1   | Definir criterios de inclusión/exclusión           | ☐      |
| 6   | F2   | Buscar artículos (Consensus + bases tradicionales) | ☐      |
| 7   | F2   | Extraer términos y sinónimos                       | ☐      |
| 8   | F2   | Diseñar cadenas de búsqueda                        | ☐      |
| 9   | F2   | Documentar estrategia de búsqueda                  | ☐      |
| 10  | F3   | Eliminar duplicados                                | ☐      |
| 11  | F3   | Configurar proyecto en Rayyan                      | ☐      |
| 12  | F3   | Cribado inicial (título/resumen)                   | ☐      |
| 13  | F3   | Documentar exclusiones                             | ☐      |
| 14  | F3   | Crear diagrama PRISMA                              | ☐      |
| 15  | F4   | Clasificar tipo de estudio                         | ☐      |
| 16  | F4   | Aplicar checklist de calidad (CASP, AMSTAR, etc.)  | ☐      |
| 17  | F4   | Asignar nivel de calidad                           | ☐      |
| 18  | F5   | Diseñar matriz de extracción                       | ☐      |
| 19  | F5   | Extraer datos de artículos                         | ☐      |
| 20  | F5   | Codificar datos cualitativos y cuantitativos       | ☐      |
| 21  | F6   | Sintetizar resultados (temas/patrones)             | ☐      |
| 22  | F6   | Detectar divergencias y vacíos                     | ☐      |
| 23  | F6   | Redactar síntesis narrativa                        | ☐      |
| 24  | F7   | Redactar el artículo (PRISMA)                      | ☐      |
| 25  | F7   | Formatear referencias                              | ☐      |
| 26  | F7   | Validar checklist PRISMA                           | ☐      |
| 27  | F7   | Preparar versión final de envío                    | ☐      |

## 🤖 **PROMPTS REUTILIZABLES POR FASE**

### 🧠 **FASE 1 – PLANIFICACIÓN**

Copy

```none
Actúa como experto en revisiones sistemáticas.
Usa el modelo [PICO / PICo / SPIDER] para formular una pregunta de investigación
sobre el tema: [TEMA].

Devuelve:
1. Pregunta estructurada.
2. Subpreguntas derivadas (3–5).
3. Componentes del modelo aplicados.
4. Justificación metodológica.
```

## Ejemplo

## 🧩 1. Pregunta principal en formato PICO

> En sistemas automáticos de evaluación de textos argumentativos (P), el uso de modelos de lenguaje grandes con procesamiento semántico profundo (I), comparado con evaluadores basados en técnicas de PLN tradicionales o modelos no contextuales (C), mejora la precisión y validez en la detección y calificación de la estructura argumentativa (O)?

## 🔍 2. Subpreguntas derivadas (3–5)

1. **¿En qué medida los LLMs aplicados al análisis de argumentación (P) logran identificar relaciones semánticas entre premisas y conclusiones (O), en comparación con modelos de clasificación supervisados tradicionales (C)?**
2. **¿Qué técnicas de procesamiento semántico o de representación de texto (I) integradas en LLMs contribuyen significativamente a mejorar la evaluación automática de la calidad argumentativa (O)?**
3. **¿Cuál es la efectividad de los evaluadores basados en LLMs (I) para detectar falacias o debilidades argumentativas (O) frente a métodos simbólicos o de reglas (C) en corpus de textos argumentativos (P)?**
4. **¿Qué nivel de interpretabilidad o explicabilidad ofrecen los evaluadores de argumentación semántica basados en LLMs (I) en comparación con modelos tradicionales de PLN (C)?**
5. **¿Cómo afecta el dominio del corpus (académico, legal, debate, etc.) (P) al desempeño de los LLMs en la evaluación semántica de la argumentación (O)?**

## ⚙️ 3. Componentes del modelo PICO aplicados

|                            |                                                                                                                                                                                                |
| -------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Componente                 | Descripción aplicada al tema                                                                                                                                                                   |
| **P (Población/Problema)** | Sistemas o tareas de _evaluación automática de argumentación_ en textos (ensayos, debates, textos persuasivos, corpus argumentativos).                                                         |
| **I (Intervención)**       | Uso de **Modelos de Lenguaje Grandes (LLMs)** con **Procesamiento de Lenguaje Natural semántico** (embedding contextuales, razonamiento semántico, evaluación automatizada basada en LLMs).    |
| **C (Comparador)**         | Métodos de **PLN tradicionales**, tales como modelos de aprendizaje supervisado, enfoques basados en reglas, embeddings estáticos (Word2Vec, GloVe) o técnicas simbólicas.                     |
| **O (Resultado)**          | **Precisión, validez, consistencia e interpretabilidad** en la detección, clasificación o puntuación de la estructura argumentativa (premisas, conclusiones, falacias, calidad argumentativa). |

## 📚 4. Justificación metodológica

1. **Pertinencia del modelo PICO**

   Aunque PICO proviene del ámbito biomédico, su estructura de **comparación formal entre intervenciones y resultados** es útil en revisiones sistemáticas en ciencia de datos y PLN, al permitir una **formulación explícita y evaluable de la intervención tecnológica** (LLMs) frente a métodos alternativos.

2. **Relevancia del enfoque comparativo**

   Los avances en modelos de lenguaje han modificado sustancialmente el desempeño de sistemas de evaluación textual. Formular la pregunta en formato PICO facilita la **síntesis cuantitativa y cualitativa** de estudios que comparen LLMs con técnicas previas, atendiendo a métricas de desempeño (F1, precisión, correlación humana).

3. **Alineación con revisiones sistemáticas de IA**
   1. El formato permite delimitar:
   2. **P:** ámbito y corpus de aplicación (argumentación).
   3. **I/C:** familia de modelos y técnicas evaluadas.
   4. **O:** indicadores de calidad y desempeño medibles.

      Esto favorece la aplicación de marcos como **PRISMA-AI** o **ROBINS-AI**, orientados a revisiones en inteligencia artificial.

4. **Transparencia y reproducibilidad**

   El formato PICO ofrece una base estructurada para diseñar estrategias de búsqueda sistemática (por ejemplo, palabras clave agrupadas por componente) y para la **codificación de variables en la extracción de datos** durante la revisión.

### 🔍 **FASE 2 – BÚSQUEDA**

Copy

```none
Diseña estrategias de búsqueda combinadas (semánticas y booleanas)
para responder la pregunta:
"[INSERTAR PREGUNTA PRINCIPAL]"

Incluye cadenas listas para PubMed, Scopus, WoS y Consensus.
Indica términos MeSH, sinónimos y operadores lógicos.
Devuelve tabla: Base | Cadena de búsqueda | Filtros | Nº esperado de resultados
```

## Ejemplo:

## 🔍 1. Derivación de términos y sinónimos por componente PICO

|                              |                                                              |                                                                                                                                                                                                         |
| ---------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Componente**               | **Concepto central**                                         | **Términos y sinónimos sugeridos (para OR)**                                                                                                                                                            |
| **P (Población / Problema)** | Evaluación de argumentación                                  | `"argument evaluation"` OR `"argumentation analysis"` OR `"argument mining"` OR `"argument quality assessment"` OR `"argumentative writing evaluation"` OR `"argument structure detection"`             |
| **I (Intervención)**         | Modelos de Lenguaje Grandes (LLMs) y procesamiento semántico | `"large language model"` OR `"LLM"` OR `"transformer model"` OR `"BERT"` OR `"GPT"` OR `"semantic analysis"` OR `"semantic evaluation"` OR `"deep contextual embedding"` OR `"semantic representation"` |
| **C (Comparador)**           | Métodos tradicionales de PLN                                 | `"traditional NLP"` OR `"rule-based system"` OR `"supervised learning"` OR `"machine learning baseline"` OR `"feature-based model"` OR `"non-contextual embedding"` OR `"Word2Vec"` OR `"GloVe"`        |
| **O (Outcome / Resultado)**  | Desempeño en evaluación argumentativa                        | `"accuracy"` OR `"validity"` OR `"reliability"` OR `"performance"` OR `"interpretability"` OR `"human correlation"` OR `"evaluation metrics"`                                                           |

## 🧩 2. Construcción de la cadena de búsqueda

Ejemplo de **cadena combinada (Scopus / Web of Science / IEEE Xplore)**

_(Usando operadores booleanos y truncamientos para captar variaciones)_

Copy

```none
( "argument evaluation" OR "argumentation analysis" OR "argument mining" OR "argument quality assessment" OR "argument structure detection" )
AND
( "large language model" OR LLM OR "transformer model" OR BERT OR GPT OR "semantic analysis" OR "deep contextual embedding" )
AND
( "traditional NLP" OR "rule-based system" OR "machine learning" OR "supervised learning" OR "non-contextual embedding" OR Word2Vec OR GloVe )
AND
( accuracy OR validity OR performance OR interpretability OR "evaluation metrics" )
```

> 💡 Puedes ajustar los campos de búsqueda a título, resumen y palabras clave:
>
> Copy
>
> ```none
> TITLE-ABS-KEY( ... )
> ```

## ⚙️ 3. Ejemplo adaptado por base de datos

### 🔸 IEEE Xplore

Copy

```none
("argumentation analysis" OR "argument mining" OR "argument evaluation")
AND ("large language model" OR "transformer" OR "GPT" OR "BERT")
AND ("evaluation" OR "accuracy" OR "semantic understanding")
```

### 🔸 Scopus

Copy

```none
TITLE-ABS-KEY(("argument evaluation" OR "argument mining" OR "argument quality assessment")
AND ("large language model" OR LLM OR "semantic analysis" OR "deep learning")
AND ("machine learning" OR "rule-based" OR "baseline model")
AND ("accuracy" OR "validity" OR "interpretability"))
```

### 🔸 Web of Science

Copy

```none
TS=("argument evaluation" OR "argument mining" OR "argumentation analysis")
AND TS=("large language model" OR "BERT" OR "GPT" OR "semantic evaluation")
AND TS=("accuracy" OR "performance" OR "interpretability")
```

## 🧠 4. Términos de control y refinamiento sugeridos

- **Campos de aplicación:** “educational writing”, “debate analysis”, “legal reasoning”, “scientific discourse”.
- **Filtros temporales:** últimos 5 años (≈ 2020–2025), debido a la rápida evolución de los LLMs.
- **Tipo de documento:** artículos de revista, conferencias revisadas por pares, datasets de evaluación.
- **Idioma:** inglés (predominante en publicaciones de PLN).

## 📚 5. Justificación de la estrategia

- **Cobertura semántica amplia:** Se incluyen términos de análisis argumentativo y evaluación automática, así como variantes de modelos (BERT, GPT, Transformer).
- **Comparación explícita:** La inclusión del bloque _C (comparador)_ permite recuperar estudios comparativos entre LLMs y métodos clásicos, lo cual es clave para revisiones sistemáticas.
- **Adaptabilidad:** La estructura modular (P, I, C, O) facilita la refinación por dominio (educativo, legal, científico).
- **Reproducibilidad:** Los términos y operadores están listos para copiar y ejecutar en bases estándar.

### 🧾 **FASE 3 – CRIBADO**

Copy

```none
Clasifica los siguientes artículos según relevancia con la pregunta:
"[INSERTAR PREGUNTA PRINCIPAL]"

Etiquetas: INCLUIR / EXCLUIR / DUDA
Criterios: [LISTA DE INCLUSIÓN Y EXCLUSIÓN]

Devuelve tabla:
Título | Clasificación | Justificación | Subtema sugerido
```

## 🧭 1. Estructura general PRISMA adaptada al tema

|                                |                                                                                                                                         |
| ------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------- |
| **Elemento PRISMA**            | **Descripción adaptada**                                                                                                                |
| **Título**                     | Evaluadores de argumentación semántica basados en Modelos de Lenguaje Grandes: revisión sistemática.                                    |
| **Objetivo principal (PICO)**  | Evaluar la efectividad y validez de los LLMs en la evaluación automática de argumentación, comparados con métodos tradicionales de PLN. |
| **Preguntas de investigación** | Formuladas según PICO (ver arriba). Incluyen precisión, validez, interpretabilidad y desempeño comparativo.                             |
| **Protocolo registrado en**    | OSF (Open Science Framework) o PROSPERO (si incluye impacto educativo o psicológico).                                                   |
| **Período de búsqueda**        | 2020–2025 (para incluir generación de LLMs recientes).                                                                                  |
| **Fuentes de información**     | Scopus, Web of Science, IEEE Xplore, ACM Digital Library, Google Scholar (para literatura gris).                                        |
| **Idioma**                     | Inglés (predominante en PLN).                                                                                                           |
| **Tipo de estudio**            | Artículos revisados por pares, conferencias, datasets, evaluaciones comparativas o de benchmark.                                        |

## 🔍 2. Criterios de inclusión y exclusión

|                         |                                                                                                               |                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| **Categoría**           | **Criterios de inclusión**                                                                                    | **Criterios de exclusión**                                                            |
| **Población / dominio** | Estudios sobre evaluación de textos argumentativos (ensayos, debates, discursos, razonamientos).              | Estudios sobre clasificación de opiniones o sentimiento sin estructura argumentativa. |
| **Intervención (I)**    | Uso de modelos LLM (GPT, BERT, T5, RoBERTa, etc.) aplicados al análisis o evaluación semántica de argumentos. | Estudios sin uso de modelos de lenguaje o centrados solo en extracción sintáctica.    |
| **Comparador (C)**      | Métodos tradicionales (PLN simbólico, supervisado, embeddings estáticos).                                     | Estudios sin comparación o sin baseline definido.                                     |
| **Resultado (O)**       | Medición de desempeño (precisión, F1, correlación con juicios humanos, interpretabilidad).                    | Estudios sin métricas de evaluación o sin resultados cuantitativos/cualitativos.      |
| **Diseño del estudio**  | Artículos empíricos, experimentales, evaluaciones de benchmark.                                               | Revisiones narrativas, resúmenes, tesis no publicadas.                                |
| **Idioma y acceso**     | Publicaciones en inglés, texto completo disponible.                                                           | Idiomas distintos o sin acceso al texto completo.                                     |

## 🧩 3. Estrategia de búsqueda (resumen)

Ya definida en el mensaje anterior (bloques PICO con términos).

👉 Se documentará en la tabla de búsqueda (por base de datos):

|                   |                         |                   |                       |
| ----------------- | ----------------------- | ----------------- | --------------------- |
| **Base de datos** | **Cadena de búsqueda**  | **N° resultados** | **Fecha de búsqueda** |
| Scopus            | \[cadena PICO completa] | —                 | —                     |
| IEEE Xplore       | \[cadena abreviada]     | —                 | —                     |
| Web of Science    | \[cadena PRISMA TS()]   | —                 | —                     |

_(Los campos se completan durante la revisión real.)_

## 📊 4. Proceso de selección (flujo PRISMA)

**Etapas del flujo:**

1. **Identificación:**
   - Resultados totales de las bases de datos (N = …).
   - Eliminación de duplicados.

2. **Cribado (screening):**
   - Revisión de títulos y resúmenes.
   - Exclusión de trabajos no relevantes (según criterios).

3. **Elegibilidad:**
   - Lectura del texto completo.
   - Aplicación detallada de los criterios PICO.

4. **Inclusión final:**
   - Artículos que cumplen todos los criterios y se analizan en profundidad.

**Representación (esquema estándar):**

Copy

```none
Identificación (N inicial)
↓
Screening (N tras eliminación de duplicados)
↓
Elegibilidad (textos completos evaluados)
↓
Inclusión (N final en revisión)
```

## 📘 5. Matriz de extracción de datos

| **ID / Fuente** | **Año** | **Autores** | **Modelo usado (LLM)** | **Tipo de tarea argumentativa** | **Comparador (baseline)** | **Métrica principal** | **Resultado clave** | **Dominio del corpus** | **Limitaciones reportadas** |

|-----------------|----------|--------------|--------------------------|----------------------------------|----------------------------|-----------------------|---------------------|--------------------------|

| Ejemplo 1 | 2023 | Kim et al. | BERT | Evaluación de calidad argumentativa | SVM + embeddings | Corr. humana | r = 0.78 | Ensayos académicos | Tamaño del corpus pequeño |

| Ejemplo 2 | 2024 | Zhang et al. | GPT-4 | Detección de falacias | Reglas simbólicas | F1-score | ↑ 10% | Debate político | Costo computacional alto |

## ⚙️ 6. Evaluación de calidad metodológica (riesgo de sesgo)

Criterios basados en **ROBINS-AI** (Risk of Bias in Non-randomized Studies for AI):

|                              |                                                    |                            |
| ---------------------------- | -------------------------------------------------- | -------------------------- |
| **Aspecto**                  | **Pregunta de evaluación**                         | **Escala sugerida**        |
| **Transparencia del modelo** | ¿Se describe el modelo (arquitectura, parámetros)? | Bajo / Medio / Alto riesgo |
| **Datos y corpus**           | ¿Se detalla el corpus y su representatividad?      | Bajo / Medio / Alto riesgo |
| **Comparador adecuado**      | ¿Se justifica el baseline o modelo control?        | Bajo / Medio / Alto riesgo |
| **Reproducibilidad**         | ¿Se ofrece código o datos abiertos?                | Bajo / Medio / Alto riesgo |
| **Métricas y validación**    | ¿Las métricas son apropiadas para argumentación?   | Bajo / Medio / Alto riesgo |

## 📈 7. Síntesis y análisis esperados

- **Síntesis cuantitativa (meta-análisis):**

  Si hay homogeneidad de métricas (p. ej. F1 o correlación humana), se pueden aplicar medidas de efecto promedio.

- **Síntesis cualitativa:**

  Si los estudios son heterogéneos, se realizará una comparación narrativa de desempeño, interpretabilidad y dominio de aplicación.

- **Subanálisis posibles:**
  - Por tipo de LLM (BERT, GPT, T5, Llama).
  - Por dominio del texto (educativo, legal, debate).
  - Por tipo de tarea argumentativa (detección, evaluación, falacias).

## 📋 8. Productos del protocolo

- **Checklist PRISMA 2020** completada.
- **Diagrama PRISMA** generado en software (R, RevMan, o Diagram.net).
- **Matriz de extracción** en Excel/CSV.
- **Reporte final estructurado** con:
  - Introducción y justificación.
  - Métodos (PICO + PRISMA).
  - Resultados (tabla comparativa).
  - Discusión de sesgos y vacíos.
  - Conclusión y perspectivas.

### ⚖️ **FASE 4 – EVALUACIÓN DE CALIDAD**

Copy

```none
Evalúa el siguiente estudio usando el checklist [CASP / AMSTAR / STROBE]:

Título: [TÍTULO]
Resumen: [RESUMEN]

Para cada criterio del checklist:
- Indica Cumple / Parcial / No cumple
- Justifica con evidencia textual
- Asigna nivel de calidad (Alta / Media / Baja)
Devuelve tabla con los resultados.
```

### 📊 **FASE 5 – EXTRACCIÓN DE DATOS**

Copy

```none
Extrae información estructurada del siguiente artículo:

Título: [TÍTULO]
Texto: [RESUMEN O TEXTO COMPLETO]

Campos a extraer:
Autor, Año, País, Tipo de estudio, Población, Variables, Resultados, Conclusiones, Nivel de evidencia

Devuelve tabla:
Variable | Dato extraído | Evidencia textual
```

### 🔬 **FASE 6 – SÍNTESIS Y ANÁLISIS**

Copy

```none
A partir de los datos extraídos de varios estudios:
[PEGA TABLA DE RESULTADOS]

Identifica:
1. Temas o categorías comunes.
2. Convergencias y divergencias.
3. Vacíos de evidencia.
4. Patrones generales (por método, contexto o resultado).

Devuelve:
- Tabla de temas: Tema | Subtema | Nº de estudios | Ejemplo
- Síntesis narrativa (200–300 palabras)
```

### 📝 **FASE 7 – REPORTE FINAL**

Copy

```none
Redacta el manuscrito final de una revisión sistemática bajo PRISMA 2020
sobre el tema: [TEMA]

Incluye:
- Resumen estructurado (Objetivo, Métodos, Resultados, Conclusiones)
- Introducción breve
- Sección de Métodos (reproducible)
- Principales resultados
- Discusión crítica
- Conclusiones alineadas con la pregunta
- Referencias (formato [APA/Vancouver])

Tono académico, objetivo y claro.
```

[![Super](./RSL_files/super-icon.svg)Made with Super](https://s.super.so/badge?utm_source=badge&utm_medium=referral&utm_content=waltercueva.super.site)
