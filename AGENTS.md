# AGENTS.md — RSL: generación de archivos DST en la industria textil

Documento de traspaso para agentes. Describe el **estado actual** del proyecto (no es un historial de cambios). La fuente de verdad metodológica es [protocolo-rsl.md](protocolo-rsl.md).

## 1. Proyecto

Revisión Sistemática de Literatura (RSL) sobre el impacto de nuevas herramientas tecnológicas (software, algoritmos, hardware, IA generativa) en la **generación de archivos de bordado DST** (formato Tajima) y su efecto en la calidad y eficiencia productiva de la industria textil, frente a la digitalización tradicional.

Se trabaja con la skill `rsl-tesis` (`.agents/skills/rsl-tesis/`). Su `SKILL.md` describe el flujo completo y [references/sintaxis-bds.md](.agents/skills/rsl-tesis/references/sintaxis-bds.md) la sintaxis de cada base. **No modificar** `RSL.md` ni los archivos de la skill.

### Preguntas de investigación

- **PG:** ¿Cuál es el impacto de los nuevos instrumentos y aplicaciones tecnológicas en la generación de archivos DST sobre las métricas de calidad y eficiencia productiva en la industria textil, en comparación con los métodos de digitalización tradicionales?
- **PD1:** ¿Qué herramientas de software, algoritmos o hardware se reportan para la creación y optimización de archivos DST?
- **PD2:** ¿Qué KPIs y métricas de calidad se usan para evaluar la precisión y eficiencia de los archivos DST en el bordado computarizado?
- **PD3:** ¿En qué contextos de la industria textil (producción en masa, personalización bajo demanda, alta costura) se han implementado estas innovaciones y con qué resultados?
- **PD4:** ¿Qué limitaciones tecnológicas o de interoperabilidad aparecen al integrar nuevos generadores de archivos DST con maquinaria textil preexistente?
- **PD5:** ¿Qué modelos conversacionales o de IA generativa se han usado para traducir especificaciones de diseño en instrucciones o archivos ejecutables por máquinas de fabricación (DST, tejido de punto, código G, CAD), transferibles a la generación de DST, y con qué métricas se evaluó su precisión frente a la digitalización o programación tradicional?

## 2. Estado actual

| Etapa | Estado | Resultado |
|---|---|---|
| Consultas por base (Scopus, WoS, ScienceDirect, IEEE CSDL) | Hecho | Sección 3 de `protocolo-rsl.md` (query + filtros ejecutados) |
| Exportación | Hecho | `bibtex/<bd>/{PX}*.bib` (+ CSV de control en `bibtex/ieee/`) |
| Consolidación por pregunta | Hecho | `bibtex/PG.bib` … `bibtex/PD5.bib` (1436 entradas) |
| Registro de búsquedas | Hecho | `Plantilla-Busqueda.csv` (26 búsquedas) |
| Volcado a plantilla | Hecho | `Plantilla-BD.csv` |
| Deduplicación | Hecho | `Plantilla-BD.csv` = **791 registros únicos** (645 duplicados eliminados; auditoría en `cribado/duplicados_auditoria.csv`) |
| Cribado por título | Hecho | `cribado/cribado_titulo.csv` (27 lotes validados): **65 INCLUIR**, **128 DUDA**, **598 EXCLUIR** |
| Texto completo (sin etapa separada de resumen: los 193 INCLUIR + DUDA se buscaron a texto completo) | Hecho | 125 recuperados, 68 no recuperados (`cribado/estado_descarga_pdfs.csv`); 11 excluidos sin evidencia + 3 sin DOI (script 22) → **111 incluidos** |
| Extracción, metadatos, BibTeX final | Hecho | `Plantilla-BD.csv`, `bibtex/todos_los_articulos.bib`, `manuscrito/references.bib` (normalizado; los 111 con DOI verificado) |
| Manuscrito Springer Nature (VCIBA) | Hecho, con decisiones pendientes | `manuscrito/manuscript.tex` (fuente principal, se edita a mano) + `manuscrito/archivos_adicionales/` (Additional files 1–4) |
| **Decisiones pendientes** | **Siguiente paso** | ver sección 5 |

## 3. Estructura de archivos

```
protocolo-rsl.md            Preguntas, consultas y filtros por base, scripts (secciones 1–10)
AGENTS.md                   Este documento
notas.md                    Notas manuales del usuario sobre filtros (ya volcadas al protocolo)
Plantilla-BD.csv            Registros únicos (791) con columnas de templates/Plantilla-BD.csv
                            + "Pregunta (origen)" (p. ej. "PG; PD1") + "Clave BibTeX"
Plantilla-Busqueda.csv      Una fila por búsqueda ejecutada
bibtex/<bd>/                Exports originales (scopus, wos, sciencedirect, ieee)
bibtex/{PX}.bib             Consolidados por pregunta, sin deduplicar
articulos_pdf/              PDFs XXX__titulo.pdf + indice_pdfs.csv (número ↔ N° de Plantilla-BD)
articulos_txt/              Markdown de cada PDF (XXX__titulo.md, sin imágenes ni referencias) + conversion_reporte.csv
cribado/                    Auditorías, lotes_entrada/, lotes_salida/ y cribado_titulo.csv
manuscrito/                 manuscript.tex (fuente principal), references.bib, figuras/, archivos_adicionales/, cover_letter.txt
templates/                  Plantillas vacías (no modificar)
scripts/                    Pipeline numerado (ver sección 4)
```

## 4. Scripts (en orden de ejecución)

| Script | Función |
|---|---|
| `scripts/01_concatenar_bibtex.py` | Une los exports de las 4 bases en `bibtex/{PX}.bib`; normaliza claves vacías, con espacios o repetidas |
| `scripts/02_bib_a_plantilla_bd.py` | Vuelca los `.bib` a `Plantilla-BD.csv` (no sobrescribe salvo `--forzar`) |
| `scripts/03_registrar_busquedas.py` | Genera `Plantilla-Busqueda.csv` leyendo queries y filtros del protocolo |
| `scripts/04_deduplicar_plantilla_bd.py` | Deduplica `Plantilla-BD.csv` por DOI y por título + año; conserva el registro con más datos |
| `scripts/05_preparar_lotes_titulo.py` | Divide `Plantilla-BD.csv` en 27 lotes de ~30 registros en `cribado/lotes_entrada/` (sin resúmenes) |
| `scripts/06_consolidar_cribado_titulo.py` | Valida 1:1 los lotes de `cribado/lotes_salida/`, genera `cribado/cribado_titulo.csv` y reporta conteos |
| `scripts/07_traducir_resumenes_aws.py` | Traduce los resúmenes de `Plantilla-BD.csv` al español con AWS Translate y terminología custom `rsl-bordado-es` |
| `scripts/08_traducir_titulos_aws.py` | Traduce los títulos de `Plantilla-BD.csv` al español con AWS Translate (`auto` → `es`) y terminología `rsl-bordado-es` |
| `scripts/09_enriquecer_scimago.py` | Rellena `País de la Revista`, `URL Solo Revista` y `Q(Scimago)` en `Plantilla-BD.csv` desde `scimagojr 2025.csv` |
| `scripts/10_renombrar_pdfs.py` | Renombra `articulos_pdf/` a `XXX__titulo_snake_case.pdf` (orden por N°) y guarda la correspondencia en `articulos_pdf/indice_pdfs.csv`; `--revertir` deshace |
| `scripts/11_pdf_a_markdown.py` | Convierte `articulos_pdf/*.pdf` a `articulos_txt/*.md` (solo texto, sin imágenes, referencias recortadas); ejecutar con `uv run --with pymupdf4llm` |
| `scripts/12_preparar_lotes_extraccion.py` | Empaqueta los 125 Markdown de `articulos_txt/` en 16 lotes de 8 artículos en `cribado/lotes_extraccion_entrada/` |
| `scripts/13_consolidar_extraccion.py` | Valida 1:1 los 16 lotes de `cribado/lotes_extraccion_salida/` y consolida `Objetivos`, `Participantes`, `Técnicas`, `Conclusiones` y `P1`–`P5` en `Plantilla-BD.csv` |
| `scripts/14_enriquecer_oa_y_enlaces_pdf.py` | Completa `Acceso Abierto (Si - No)` y `Enlace Original (pdf)` en `Plantilla-BD.csv` vía OpenAlex |
| `scripts/15_consolidar_metadatos_y_analisis.py` | Consolida `País`, `Tipo de investigación`, `Análisis del resumen` e `Incluido por Resumen` desde `cribado/lotes_metadatos_salida/` |
| `scripts/16_generar_bib_incluidos.py` | Genera `bibtex/todos_los_articulos.bib` con los 111 artículos incluidos (114 antes del script 22) (`Incluido para el análisis = Si`) |
| `scripts/17_preparar_datos_manuscrito.py` | Genera `manuscrito/references.bib`, `estadisticas_rsl.json` y paquetes compactos `rq1.md`–`rq5.md` e `indicadores_corpus.md` |
| `scripts/18_generar_figuras.py` | Genera las 3 figuras vectoriales en blanco y negro (`.svg` y `.pdf`) en `manuscrito/figuras/` |
| `scripts/19_ensamblar_manuscrito.py` | Ensambló el borrador de `manuscrito/manuscript.tex`; ya no lo sobrescribe salvo con `--forzar` (el `.tex` se edita a mano) |
| `scripts/20_normalizar_referencias.py` | Limpia `manuscrito/references.bib` tras el 17: quita "Cited by" y campos de Scopus, normaliza DOI, URL oficial para las 3 entradas sin DOI, protege siglas en títulos, ubicaciones de editoriales |
| `scripts/22_excluir_referencias_sin_doi.py` | Excluye los 3 incluidos sin DOI en `Plantilla-BD.csv` (después: 16 → 17 → 20 → 18 → 23 → 21) |
| `scripts/23_traducir_archivos_adicionales_aws.py` | Traduce al inglés (AWS Translate) los textos libres de los Additional files 3 y 4 a una caché `manuscrito/datos/traducciones_en.json`; `uv run --with boto3` |
| `scripts/24_preparar_articulos_incluidos.py` | Crea `articulos_incluidos/` (gitignored): enlaces duros a los 111 PDF incluidos + `articulos_incluidos.bib` para Zotero con PDF adjuntos |
| `scripts/25_empaquetar_zenodo.py` | Genera `zenodo/rsl_dst_replication_package_v1.zip` (gitignored) para Zenodo, sin resúmenes, PDF ni credenciales |
| `scripts/26_filtro_git_sin_resumenes.py` | Filtro git (`.gitattributes`) que guarda `Plantilla-BD.csv` y `cribado/Plantilla-BD_antes_dedup.csv` sin columnas de resumen; también se usó para reescribir el historial |
| `scripts/21_generar_archivos_adicionales.py` | Genera Additional files 1–4 (`.xlsx`) en `manuscrito/archivos_adicionales/` y comprueba que cuadran con el embudo PRISMA; ejecutar con `uv run --with openpyxl` |

## 5. Siguiente paso: decisiones pendientes del manuscrito

- **PRISMA 2020:** decidir cómo cubrir los ítems marcados `NOT REPORTED` en `Additional_file_1_PRISMA_2020_checklist.xlsx` (11/18 riesgo de sesgo, 14/21 sesgo de publicación, 15/22 certeza de la evidencia, 24a/24b registro y protocolo). Al cambiarlos, actualizar la lista `PRISMA` del script 21 y regenerar.
- **Transparencia de IA:** hecho (Gemini 4 Hydrogen/Neon en Antigravity; Claude Opus 5.5, esfuerzo medio). No existe registro de una muestra verificada a mano: el autor revisó varios artículos al azar (número y cuáles no registrados) y las correcciones también se hicieron con IA; así se declara en las secciones 3.4 y 7.7 y en la declaración de IA.
- **Zenodo:** DOI reservado 10.5281/zenodo.25161933, ya citado en el manuscrito y la carta. Falta subir `zenodo/rsl_dst_replication_package_v1.zip` y publicar el registro (si los datos cambian, regenerar con el script 25 y publicar una nueva versión).
- **GitHub:** el historial se reescribió (2026-12-13) sin PDF, textos completos, exports, resúmenes ni manuscrito (ver sección 6, regla 7). El manuscrito se añade tras la aceptación (quitarlo de `.gitignore`).
- **Referencias sin DOI:** resuelto; excluidas con el script 22 (111 incluidos).

### Criterios de cribado (aplicables a título y resumen)

**INCLUIR** si el estudio trata directamente de:
- bordado computarizado o a máquina, digitalización de bordados, generación u optimización de puntadas o trayectorias de puntada, formatos de archivo de bordado (DST, Tajima, etc.);
- software, algoritmos, CAD/CAM o hardware aplicados al bordado o a la conversión de diseños textiles en instrucciones de máquina;
- métricas de calidad o eficiencia del bordado computarizado (calidad de puntada, roturas de hilo, tiempos de producción);
- personalización, producción en masa o alta costura **con** bordado o generación automatizada de diseños para máquinas textiles;
- IA generativa, LLMs o modelos conversacionales que traducen especificaciones de diseño en instrucciones ejecutables por máquinas (G-code, CNC, CAD paramétrico, tejido de punto, bordado). Es el núcleo de PD5 y aplica aunque no sea del sector textil.

**EXCLUIR** si el resumen confirma que es ajeno:
- otros dominios sin relación con fabricación digital (biología, medicina, genética, agricultura, finanzas, big data genérico, redes, etc.);
- CAD/CAM de otros sectores sin traducción de diseño a instrucciones de máquina (p. ej., odontología, prótesis);
- temas textiles sin componente de digitalización ni de generación de instrucciones de máquina (economía o sostenibilidad del sector, química de tintes, fibras, historia o antropología del bordado);
- textiles electrónicos o sensores bordados donde solo se evalúa desempeño eléctrico/RF/biomédico sin estudiar digitalización, generación de archivos ni parámetros/optimización del proceso de bordado;
- LLMs o IA generativa aplicados a tareas que no generan instrucciones o archivos para máquinas de fabricación (chatbots generales, educación, texto);
- notas comerciales, noticias de ferias o publicidad (p. ej., revistas comerciales sin estudio técnico o empírico).

## 6. Reglas de trabajo

1. **No leer completos los archivos grandes** (`Plantilla-BD.csv`, `cribado/*.csv`, `bibtex/*.bib`). Para inspeccionar esquemas, conteos o subconjuntos, usar scripts Python cortos.
2. **Los scripts nuevos van en `scripts/`**, con un prefijo numérico de dos dígitos según su orden de ejecución (el siguiente libre es `27_`) y rutas relativas a la raíz (`Path(__file__).resolve().parent.parent`).
3. **Cada script nuevo se registra en `protocolo-rsl.md`** (nueva sección numerada). Este `AGENTS.md` se actualiza para reflejar el estado actual.
4. **No sobrescribir trabajo manual:** no ejecutar `02_bib_a_plantilla_bd.py --forzar` una vez que haya ediciones en `Plantilla-BD.csv`.
5. **Lotes de subagentes:** ~30 títulos por lote. Cada lote de salida debe conservar 1:1 los `N°` del lote de entrada, y esto se valida con un script antes de consolidar.
6. **Idioma:** documentación y comunicación en español.
7. **Repositorio público:** no versionar PDF, textos completos, exports de `bibtex/`, resúmenes ni el manuscrito (ya están en `.gitignore`). En un clon nuevo configurar el filtro: `git config filter.sinresumenes.clean "python3 scripts/26_filtro_git_sin_resumenes.py"`, `git config filter.sinresumenes.smudge cat`, `git config filter.sinresumenes.required true`. Cuidado: `git checkout`/`restore` de `Plantilla-BD.csv` lo sobrescribe con la versión sin resúmenes.
