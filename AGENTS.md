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
| **Cribado por título** | **Siguiente paso** | ver sección 5 |
| Cribado por resumen (casos DUDA) | Pendiente | — |
| Texto completo, metadatos, BibTeX final, `RSL.xlsx` | Pendiente | — |

## 3. Estructura de archivos

```
protocolo-rsl.md            Preguntas, consultas y filtros por base, scripts (secciones 1–8)
AGENTS.md                   Este documento
notas.md                    Notas manuales del usuario sobre filtros (ya volcadas al protocolo)
Plantilla-BD.csv            Registros únicos (791) con columnas de templates/Plantilla-BD.csv
                            + "Pregunta (origen)" (p. ej. "PG; PD1") + "Clave BibTeX"
Plantilla-Busqueda.csv      Una fila por búsqueda ejecutada
bibtex/<bd>/                Exports originales (scopus, wos, sciencedirect, ieee)
bibtex/{PX}.bib             Consolidados por pregunta, sin deduplicar
cribado/                    Auditorías y salidas del cribado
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

## 5. Siguiente paso: cribado por título

- Entrada: `Plantilla-BD.csv` (791 registros). Usar solo `N°`, `Título original`, `Revista`, `Año de la publicación` y `Pregunta (origen)`. **No usar resúmenes en esta fase.**
- Decisión por registro: `INCLUIR`, `EXCLUIR` o `DUDA`, con una justificación breve (≤ 15 palabras).
- Los `DUDA` pasan después al cribado por resumen. Ante la duda, usar `DUDA`, no `EXCLUIR`.
- Salidas previstas: `cribado/lotes_entrada/lote_XX.csv`, `cribado/lotes_salida/lote_XX.csv` y el consolidado `cribado/cribado_titulo.csv`. En esta fase `Plantilla-BD.csv` no se modifica.

### Criterios de cribado por título

**INCLUIR** si el título indica relación directa con:
- bordado computarizado o a máquina, digitalización de bordados, generación u optimización de puntadas o trayectorias de puntada, formatos de archivo de bordado (DST, Tajima, etc.);
- software, algoritmos, CAD/CAM o hardware aplicados al bordado o a la conversión de diseños textiles en instrucciones de máquina;
- métricas de calidad o eficiencia del bordado computarizado (calidad de puntada, roturas de hilo, tiempos de producción);
- personalización, producción en masa o alta costura **con** bordado o generación automatizada de diseños para máquinas textiles;
- IA generativa, LLMs o modelos conversacionales que traducen especificaciones de diseño en instrucciones ejecutables por máquinas (G-code, CNC, CAD paramétrico, tejido de punto, bordado). Es el núcleo de PD5 y aplica aunque no sea del sector textil.

**EXCLUIR** si el título es claramente ajeno:
- otros dominios sin relación con fabricación digital (biología, medicina, genética, agricultura, finanzas, big data genérico, redes, etc.);
- CAD/CAM de otros sectores sin traducción de diseño a instrucciones de máquina (p. ej., odontología, prótesis);
- temas textiles sin componente de digitalización ni de generación de instrucciones de máquina (economía o sostenibilidad del sector, química de tintes, fibras, historia o antropología del bordado);
- LLMs o IA generativa aplicados a tareas que no generan instrucciones o archivos para máquinas de fabricación (chatbots generales, educación, texto);
- notas comerciales, noticias de ferias o publicidad (p. ej., títulos de revistas comerciales como "Printwear and Promotion 2009").

**DUDA** si el título es ambiguo; por ejemplo, textiles electrónicos o sensores bordados donde no se sabe si se estudia el proceso de bordado o digitalización, o automatización textil genérica.

## 6. Reglas de trabajo

1. **No leer completos los archivos grandes** (`Plantilla-BD.csv`, `cribado/*.csv`, `bibtex/*.bib`). Para inspeccionar esquemas, conteos o subconjuntos, usar scripts Python cortos.
2. **Los scripts nuevos van en `scripts/`**, con un prefijo numérico de dos dígitos según su orden de ejecución (el siguiente libre es `05_`) y rutas relativas a la raíz (`Path(__file__).resolve().parent.parent`).
3. **Cada script nuevo se registra en `protocolo-rsl.md`** (nueva sección numerada). Este `AGENTS.md` se actualiza para reflejar el estado actual.
4. **No sobrescribir trabajo manual:** no ejecutar `02_bib_a_plantilla_bd.py --forzar` una vez que haya ediciones en `Plantilla-BD.csv`.
5. **Lotes de subagentes:** ~30 títulos por lote. Cada lote de salida debe conservar 1:1 los `N°` del lote de entrada, y esto se valida con un script antes de consolidar.
6. **Idioma:** documentación y comunicación en español.
