# Sintaxis y Reglas por Base de Datos

Antes de generar consultas, confirmar con el usuario a qué bases tiene acceso real. Por defecto en el campus virtual UPAO se accede a **Web of Science** y **ScienceDirect**; **no asumir** acceso a Scopus u otras bases pagadas sin confirmarlo primero. Excluir bases ajenas al tema (p. ej., PubMed en tesis de ingeniería/software).

---

## 1. Web of Science (Campus Virtual UPAO)

- **Modo:** *Advanced Search* con etiqueta de campo `TS=` (*Topic*: busca en título, resumen, *Author Keywords* y *Keywords Plus*).
- **Operadores booleanos:** en **MAYÚSCULAS** (`AND`, `OR`, `NOT`). Usar paréntesis para agrupar:
  `TS=((termino1 OR "frase exacta") AND (termino2 OR variacion*))`
- **Comodines (`*`, `?`, `$`):** válidos **fuera** de comillas dobles (`calibrat*`, `vulnerabilit*`). **Nunca** usar `*` dentro de `"..."`.
- **Filtros recomendados:** rango de años definido en el protocolo, idioma (generalmente `English`), tipo (`Article`, `Proceeding Paper`) y `Open Access` (salvo indicación contraria).
- **Exportación recomendada:** formato **BibTeX** (`.bib`) incluyendo registro completo / abstract, guardado en `export/p{x}-wos.bib`.

---

## 2. ScienceDirect (Campus Virtual UPAO)

- **Modo:** *Advanced Search* (formulario por campos, **no** es una query única tipo código).
- **Límite estricto:** máximo **8 conectores booleanos (`AND`, `OR`, `NOT`) por campo**. Si se excede, la plataforma rechaza la consulta.
- **Comodines:** **no usar `*` dentro de comillas** (ScienceDirect ya lematiza plurales y formas básicas automáticamente; preferir palabras simples o frases exactas sin `*`).
- **Campos principales a usar en combinación:**
  - `Title, abstract or author-specified keywords`: colocar aquí el núcleo temático (≤ 6 conectores).
  - `Find articles with these terms`: colocar aquí los términos complementarios de la subpregunta (≤ 7 conectores).
  - `Year(s)`: rango definido (p. ej., `2023-2026`).
  - *(Otros campos disponibles en la UI: `Title`, `In this journal or book title`, `Author(s)`, `Author affiliation`, `Volume(s)`, `Issue(s)`, `Page(s)`, `References`, `ISSN or ISBN`).*
- **Filtros laterales:** *Subject area* pertinente al tema (p. ej., `Computer Science`, `Engineering`), *Open access* (preferentemente marcado) y tipo de artículo.
- **Exportación recomendada:** formato **BibTeX** (`.bib`) con citas y resúmenes, guardado en `export/p{x}-sd.bib`.

---

## 3. IEEE Computer Society Digital Library — CSDL (solo si confirma suscripción IEEE)

- **URL obligatoria:** **`https://www.computer.org/csdl/home`** (no enviar al usuario a IEEE Xplore a secas salvo que confirme acceso institucional completo a todo IEEE Xplore).
- **Importante — Basic Search vs. Advanced Search en CSDL:**
  - **Usar *Basic Search* (`www.computer.org/csdl/search/default`):** sí acepta frases exactas `"..."`, operadores en **MAYÚSCULAS** (`AND`, `OR`, `NOT`), agrupación `(...)` y prefijos opcionales (`title:`, `abstract:`, `keywordsString:`).
  - **No usar sintaxis de IEEE Xplore:** no funciona `"All Metadata":` ni se requieren comodines `*` (CSDL aplica *stemming* automático sobre palabras sueltas; para frases entre comillas incluir variantes explícitas con `OR` si es crítico).
  - *Nota sobre Advanced Search en CSDL:* su constructor por filas (`Add Row` / `Split Group`) trata cada caja de texto como frase literal e ignora `AND`/`OR`/comillas/comodines escritos dentro de una fila.
- **Filtros laterales en CSDL:** *Publication Year*, *Content Type* (`Journals`, `Conference publications`), y selector de acceso (*Open-access* / *Subscribed publications*).
- **Exportación:** CSDL exporta en **BibTeX** (`.bib`) o **CSV** (`p{x}-ieee-results.csv`); cualquiera de ambos formatos es soportado por los scripts de la skill. *(Nota: el CSV de CSDL no incluye columna de año ni OA).*

---

## 4. Cualquier otra base de datos (Scopus, ACM DL, SpringerLink, etc.)

- Si el usuario confirma acceso a otra base de datos distinta a las tres anteriores:
  1. **Investigar primero** (mediante búsqueda web o inspección de su página de búsqueda avanzada) su sintaxis exacta, códigos de campo (p. ej., `TITLE-ABS-KEY(...)` en Scopus), límites de longitud/operadores, soporte de comodines y formatos de exportación disponibles.
  2. **Nunca reutilizar a ciegas** la sintaxis de otra plataforma.
  3. Guardar los exportados en `export/` con el patrón `p{x}-<bd>.csv` o `p{x}-<bd>.bib`.
