#!/usr/bin/env python3
"""Genera los archivos adicionales (Additional files 1-4) del manuscrito en manuscrito/archivos_adicionales/.

Ejecutar desde la raíz:  uv run --with openpyxl python3 scripts/21_generar_archivos_adicionales.py

  1. Additional_file_1_PRISMA_2020_checklist.xlsx    Checklist PRISMA 2020 con la ubicación de cada ítem.
  2. Additional_file_2_search_strategies.xlsx         Las 26 consultas (Plantilla-Busqueda.csv).
  3. Additional_file_3_screening_and_selection.xlsx   Los 791 registros únicos: cribado, recuperación, elegibilidad.
  4. Additional_file_4_data_extraction.xlsx           Datos extraídos de los 125 textos completos.

No incluye resúmenes (protegidos por derechos de autor de las editoriales) ni PDFs de terceros.
Los campos de texto libre (justificaciones, extracción) se publican en inglés, traducidos con Amazon Translate
por scripts/23_traducir_archivos_adicionales_aws.py (caché manuscrito/datos/traducciones_en.json); si falta
la caché, se publican en español. Los originales en español se conservan en Plantilla-BD.csv.
Cada libro lleva una hoja README con la descripción y el diccionario de datos.
"""
import csv
import json
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent.parent
SALIDA = ROOT / "manuscrito" / "archivos_adicionales"
STATS = ROOT / "manuscrito" / "datos" / "estadisticas_rsl.json"
CACHE_EN = ROOT / "manuscrito" / "datos" / "traducciones_en.json"
TRAD = json.loads(CACHE_EN.read_text(encoding="utf-8")) if CACHE_EN.exists() else {}
IDIOMA = "English, machine-translated from Spanish with Amazon Translate" if TRAD else "Spanish"
SIN_DOI = {"574", "692", "697"}  # excluidos por no tener DOI (scripts/22_excluir_referencias_sin_doi.py)


def en(texto: str) -> str:
    """Traducción al inglés desde la caché (o el original si no está)."""
    t = (texto or "").strip()
    return TRAD.get(t, t)

RQ = {"PG": "MRQ", "PD1": "RQ1", "PD2": "RQ2", "PD3": "RQ3", "PD4": "RQ4", "PD5": "RQ5"}
DECISION = {"INCLUIR": "Include", "EXCLUIR": "Exclude", "DUDA": "Uncertain"}
RECUPERACION = {
    "Descargado (Chrome)": "Retrieved",
    "Descargado (Zotero)": "Retrieved",
    "Descargado (OA directo)": "Retrieved",
    "Sin acceso": "Not retrieved: paywall or no publisher access",
    "Faltante": "Not retrieved: not found (2000-2009 trade item without DOI)",
    "Bloqueado": "Not retrieved: blocked by anti-bot protection",
    "Error": "Not retrieved: broken DOI or unavailable publisher site",
}
DISENO = {
    "Desarrollo tecnológico": "Technological development",
    "Experimental": "Experimental",
    "Revisión de literatura": "Literature review",
    "Estudio de caso": "Case study",
    "Descriptiva / Exploratoria": "Descriptive / exploratory",
    "Mixta": "Mixed methods",
}
FILTROS = {
    "Ninguno": "None",
    "Open Access (panel de resultados).": "Open Access (results-panel filter).",
    "años 2021–2026, artículos y revisiones, áreas ENGI y COMP (incluidos en la query).":
        "Years 2021–2026, articles and reviews, subject areas ENGI and COMP (included in the query string).",
    "Open Access (panel de resultados); Research Areas = Engineering y Computer Science (equivalente a SUBJAREA ENGI/COMP); PY=(2021-2026) y DT=(Article OR Review) dentro de la query.":
        "Open Access (results-panel filter); Research Areas = Engineering and Computer Science (equivalent to Scopus SUBJAREA ENGI/COMP); PY=(2021-2026) and DT=(Article OR Review) included in the query string.",
}


def leer_csv(ruta: Path) -> list[dict]:
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def rq(origen: str) -> str:
    partes = []
    for p in origen.split(";"):
        p = p.strip()
        base, _, sub = p.partition("-")
        partes.append(RQ.get(base, base) + (f" (sub-query {sub})" if sub else ""))
    return "; ".join(partes)


def hoja(wb: Workbook, titulo: str, encabezados: list[str], filas: list[list], anchos: list[int]):
    ws = wb.create_sheet(titulo)
    ws.append(encabezados)
    for c in ws[1]:
        c.font = Font(bold=True)
        c.alignment = Alignment(wrap_text=True, vertical="top")
    for fila in filas:
        ws.append(fila)
    for i, ancho in enumerate(anchos, start=1):
        ws.column_dimensions[get_column_letter(i)].width = ancho
    for fila in ws.iter_rows(min_row=2):
        for c in fila:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "A2"
    return ws


def readme(wb: Workbook, titulo: str, descripcion: list[str], diccionario: list[tuple[str, str]]):
    ws = wb.active
    ws.title = "README"
    ws.append([titulo])
    ws["A1"].font = Font(bold=True, size=13)
    ws.append([])
    for linea in descripcion:
        ws.append([linea])
    ws.append([])
    if diccionario:
        ws.append(["Column", "Description"])
        for c in ws[ws.max_row]:
            c.font = Font(bold=True)
        for fila in diccionario:
            ws.append(list(fila))
    ws.column_dimensions["A"].width = 42
    ws.column_dimensions["B"].width = 110
    for fila in ws.iter_rows():
        for c in fila:
            c.alignment = Alignment(wrap_text=True, vertical="top")


COMUN = [
    "Review: Technological instruments and generative AI for DST embroidery file generation: a systematic literature review.",
    "Authors: Carlos Alonso Díaz Uceda; Walter Manuel Cueva Chávez (Universidad Privada Antenor Orrego, Trujillo, Peru).",
]

# ---------------------------------------------------------------------------------------------
# Additional file 1 — PRISMA 2020 checklist
# Ubicaciones según la numeración del manuscrito compilado (secciones, tablas y figuras).
# "NOT REPORTED" = ítem que el manuscrito aún no cubre (decisión pendiente de los autores).
# ---------------------------------------------------------------------------------------------
PRISMA = [
    ("TITLE", "1", "Title", "Identify the report as a systematic review.", "Title"),
    ("ABSTRACT", "2", "Abstract", "See the PRISMA 2020 for Abstracts checklist.", "Abstract (partially: risk of bias, funding and registration are not stated in the abstract)"),
    ("INTRODUCTION", "3", "Rationale", "Describe the rationale for the review in the context of existing knowledge.", "Sections 1 and 2"),
    ("INTRODUCTION", "4", "Objectives", "Provide an explicit statement of the objective(s) or question(s) the review addresses.", "Section 1; Section 3.1"),
    ("METHODS", "5", "Eligibility criteria", "Specify the inclusion and exclusion criteria for the review and how studies were grouped for the syntheses.", "Section 3.3 (criteria, including the DOI criterion added after full-text assessment); Section 3.4 (grouping for synthesis)"),
    ("METHODS", "6", "Information sources", "Specify all databases, registers, websites, organisations, reference lists and other sources searched or consulted to identify studies. Specify the date when each source was last searched or consulted.", "Section 3.2; Table 1; Additional file 2 (execution date of each query)"),
    ("METHODS", "7", "Search strategy", "Present the full search strategies for all databases, registers and websites, including any filters and limits used.", "Additional file 2; Table 1"),
    ("METHODS", "8", "Selection process", "Specify the methods used to decide whether a study met the inclusion criteria, including how many reviewers screened each record and each report retrieved, whether they worked independently, and if applicable, details of automation tools used in the process.", "Sections 3.3 and 3.4 (LLM agents, automated integrity checks, human verification of a sample)"),
    ("METHODS", "9", "Data collection process", "Specify the methods used to collect data from reports, including how many reviewers collected data from each report, whether they worked independently, any processes for obtaining or confirming data from study investigators, and if applicable, details of automation tools used in the process.", "Sections 3.3 and 3.4"),
    ("METHODS", "10a", "Data items", "List and define all outcomes for which data were sought.", "Section 3.3 (extraction fields); Additional file 4"),
    ("METHODS", "10b", "Data items", "List and define all other variables for which data were sought.", "Section 3.3; Additional file 4"),
    ("METHODS", "11", "Study risk of bias assessment", "Specify the methods used to assess risk of bias in the included studies.", "NOT REPORTED (pending decision)"),
    ("METHODS", "12", "Effect measures", "Specify for each outcome the effect measure(s) used in the synthesis or presentation of results.", "Not applicable: no effect measures were pooled; outcomes are reported as given in the primary studies (Section 3.4)"),
    ("METHODS", "13a", "Synthesis methods", "Describe the processes used to decide which studies were eligible for each synthesis.", "Sections 3.3 and 3.4"),
    ("METHODS", "13b", "Synthesis methods", "Describe any methods required to prepare the data for presentation or synthesis.", "Not applicable (no data conversion or imputation)"),
    ("METHODS", "13c", "Synthesis methods", "Describe any methods used to tabulate or visually display results of individual studies and syntheses.", "Section 3.4; Tables 2-8; Figures 2-3"),
    ("METHODS", "13d", "Synthesis methods", "Describe any methods used to synthesize results and provide a rationale for the choice(s).", "Section 3.4 (narrative thematic synthesis); Section 7.7 (rationale: heterogeneity precluded meta-analysis)"),
    ("METHODS", "13e", "Synthesis methods", "Describe any methods used to explore possible causes of heterogeneity among study results.", "Not applicable (no statistical synthesis)"),
    ("METHODS", "13f", "Synthesis methods", "Describe any sensitivity analyses conducted to assess robustness of the synthesized results.", "Not applicable (no statistical synthesis)"),
    ("METHODS", "14", "Reporting bias assessment", "Describe any methods used to assess risk of bias due to missing results in a synthesis (arising from reporting biases).", "NOT REPORTED (pending decision)"),
    ("METHODS", "15", "Certainty assessment", "Describe any methods used to assess certainty (or confidence) in the body of evidence for an outcome.", "NOT REPORTED (pending decision)"),
    ("RESULTS", "16a", "Study selection", "Describe the results of the search and selection process, from the number of records identified in the search to the number of studies included in the review, ideally using a flow diagram.", "Section 3.3; Figure 1"),
    ("RESULTS", "16b", "Study selection", "Cite studies that might appear to meet the inclusion criteria, but which were excluded, and explain why they were excluded.", "Additional file 3 (14 reports excluded at full text, with reasons: 11 without evidence for any research question, 3 without a DOI)"),
    ("RESULTS", "17", "Study characteristics", "Cite each included study and present its characteristics.", "Section 4; Tables 2-6; Additional file 4"),
    ("RESULTS", "18", "Risk of bias in studies", "Present assessments of risk of bias for each included study.", "NOT REPORTED (pending decision)"),
    ("RESULTS", "19", "Results of individual studies", "For all outcomes, present, for each study: (a) summary statistics for each group (where appropriate) and (b) an effect estimate and its precision.", "Sections 5.1-5.5; Tables 2-8; Additional file 4"),
    ("RESULTS", "20a", "Results of syntheses", "For each synthesis, briefly summarise the characteristics and risk of bias among contributing studies.", "Sections 5.1-5.5 (characteristics; risk of bias not assessed)"),
    ("RESULTS", "20b", "Results of syntheses", "Present results of all statistical syntheses conducted.", "Not applicable (no statistical synthesis)"),
    ("RESULTS", "20c", "Results of syntheses", "Present results of all investigations of possible causes of heterogeneity among study results.", "Not applicable"),
    ("RESULTS", "20d", "Results of syntheses", "Present results of all sensitivity analyses conducted to assess the robustness of the synthesized results.", "Not applicable"),
    ("RESULTS", "21", "Reporting biases", "Present assessments of risk of bias due to missing results (arising from reporting biases) for each synthesis assessed.", "NOT REPORTED (pending decision)"),
    ("RESULTS", "22", "Certainty of evidence", "Present assessments of certainty (or confidence) in the body of evidence for each outcome assessed.", "NOT REPORTED (pending decision)"),
    ("DISCUSSION", "23a", "Discussion", "Provide a general interpretation of the results in the context of other evidence.", "Sections 7.1-7.5"),
    ("DISCUSSION", "23b", "Discussion", "Discuss any limitations of the evidence included in the review.", "Section 7.7"),
    ("DISCUSSION", "23c", "Discussion", "Discuss any limitations of the review processes used.", "Section 7.7"),
    ("DISCUSSION", "23d", "Discussion", "Discuss implications of the results for practice, policy, and future research.", "Sections 7.6 and 8"),
    ("OTHER INFORMATION", "24a", "Registration and protocol", "Provide registration information for the review, including register name and registration number, or state that the review was not registered.", "NOT REPORTED (pending decision)"),
    ("OTHER INFORMATION", "24b", "Registration and protocol", "Indicate where the review protocol can be accessed, or state that a protocol was not prepared.", "NOT REPORTED (pending decision)"),
    ("OTHER INFORMATION", "24c", "Registration and protocol", "Describe and explain any amendments to information provided at registration or in the protocol.", "Section 3.2 and Table 1 (database-specific filters); Section 3.3 (DOI criterion added after full-text assessment); Section 7.7"),
    ("OTHER INFORMATION", "25", "Support", "Describe sources of financial or non-financial support for the review, and the role of the funders or sponsors in the review.", "Declarations (Funding; Acknowledgements)"),
    ("OTHER INFORMATION", "26", "Competing interests", "Declare any competing interests of review authors.", "Declarations (Competing interests)"),
    ("OTHER INFORMATION", "27", "Availability of data, code and other materials", "Report which of the following are publicly available and where they can be found: template data collection forms; data extracted from included studies; data used for all analyses; analytic code; any other materials used in the review.", "Declarations (Availability of data and materials); Additional files 1-4"),
]


def archivo_1():
    wb = Workbook()
    readme(wb, "Additional file 1 — PRISMA 2020 checklist", COMUN + [
        "Completed PRISMA 2020 checklist (Page MJ et al., BMJ 2021;372:n71). Item wording follows the official checklist.",
        "'Location where item is reported' refers to the section, table, figure or additional file of the manuscript.",
        "Items marked 'NOT REPORTED' are not covered by the current version of the manuscript.",
    ], [])
    hoja(wb, "PRISMA 2020", ["Section and topic", "Item #", "Topic", "Checklist item", "Location where item is reported"],
         [list(p) for p in PRISMA], [18, 7, 26, 80, 60])
    return wb


def archivo_2():
    busquedas = leer_csv(ROOT / "Plantilla-Busqueda.csv")
    filas = []
    for b in busquedas:
        filtro = b["Filtro"].strip()
        filas.append([int(b["N°"]), b["Fecha de búsqueda"], b["Base de datos"], rq(b["PX"]),
                      b["Query de búsqueda"], FILTROS.get(filtro, filtro), int(b["Total de Resultados"])])
    total = sum(f[-1] for f in filas)
    filas.append(["", "", "Total", "", "", "", total])
    wb = Workbook()
    readme(wb, "Additional file 2 — Search strategies", COMUN + [
        f"Full search strategy of the {len(busquedas)} executed database queries ({total} records retrieved before deduplication).",
        "MRQ = main research question; RQ1-RQ5 = specific research questions (Section 3.1 of the manuscript).",
        "ScienceDirect limits queries to 8 Boolean connectors, so RQ5 was split into three sub-queries (A, B, C); sub-query A returned 0 records.",
    ], [
        ("Query no.", "Sequential identifier of the query."),
        ("Date executed", "Date on which the query was run (YYYY-MM-DD)."),
        ("Database", "Scopus, Web of Science Core Collection, ScienceDirect or IEEE Computer Society Digital Library (CSDL)."),
        ("Research question", "Research question the query was designed for."),
        ("Search string", "Exact query string as executed, in the native syntax of the database."),
        ("Filters applied", "Filters applied in the database interface or inside the query string."),
        ("Records retrieved (n)", "Number of records exported from the database."),
    ])
    hoja(wb, "Search strategies", ["Query no.", "Date executed", "Database", "Research question", "Search string",
                                   "Filters applied", "Records retrieved (n)"], filas, [9, 13, 16, 18, 90, 50, 12])
    return wb, total


def registros():
    bd = {r["N°"]: r for r in leer_csv(ROOT / "Plantilla-BD.csv")}
    titulo = {r["N°"]: r for r in leer_csv(ROOT / "cribado" / "cribado_titulo.csv")}
    descarga = {r["N°"]: r for r in leer_csv(ROOT / "cribado" / "estado_descarga_pdfs.csv")}
    assert set(bd) == set(titulo), "Plantilla-BD y cribado_titulo no coinciden 1:1"
    return bd, titulo, descarga


def elegibilidad(r: dict, recuperado: bool, candidato: bool) -> str:
    if r["Incluido para el análisis SI/NO)"] == "Si":
        return "Included"
    if r["N°"] in SIN_DOI:
        return "Excluded at full text: no DOI"
    if r["Incluido por Resumen (Si - No)"] == "No":
        return "Excluded at full text: no evidence for any research question"
    if candidato and not recuperado:
        return "Not assessed (full text not retrieved)"
    return "Excluded at title screening" if not candidato else "Not assessed"


def archivo_3():
    bd, titulo, descarga = registros()
    filas = []
    for n in sorted(bd, key=int):
        r, t = bd[n], titulo[n]
        d = descarga.get(n)
        candidato = t["Decisión"] in ("INCLUIR", "DUDA")
        estado = RECUPERACION[d["Estado"]] if d else "Not sought (excluded at title screening)"
        recuperado = estado == "Retrieved"
        filas.append([
            int(n), r["Título original"], r["Año de la publicación"], r["Revista"], r["BASE DE DATOS (SCOPUS-WOS-Etc)"],
            rq(r["Pregunta (origen)"]), r["URL (doi)"], DECISION[t["Decisión"]], en(t["Justificación"]), estado,
            en((d or {}).get("Notas", "")), elegibilidad(r, recuperado, candidato),
            ("No DOI (persistent identifier) available; criterion added after full-text assessment."
             if n in SIN_DOI else en(r["Análisis del resumen"]) if r["Incluido por Resumen (Si - No)"] == "No" else ""),
            r["Clave BibTeX"] if r["Incluido para el análisis SI/NO)"] == "Si" else "",
        ])
    wb = Workbook()
    readme(wb, "Additional file 3 — Screening and selection log", COMUN + [
        f"One row per unique record after deduplication ({len(filas)} records).",
        "Abstracts are not distributed because they are protected by the publishers' copyright.",
        f"Title-screening decisions and justifications were produced by LLM agents (Section 3.4 of the manuscript). Free-text fields: {IDIOMA}.",
    ], [
        ("Record ID", "Identifier of the unique record (column N° of the review database)."),
        ("Title", "Original title as exported by the database."),
        ("Year", "Publication year."),
        ("Venue", "Journal, proceedings or magazine."),
        ("Database (retained record)", "Database of the record kept after deduplication (the most complete duplicate)."),
        ("Research question(s) of origin", "Queries that retrieved the record (MRQ, RQ1-RQ5)."),
        ("DOI or URL", "DOI link or, when no DOI was exported, the database record URL."),
        ("Title-screening decision", "Include, Exclude or Uncertain. Include and Uncertain records were sought in full text."),
        ("Title-screening justification", "Brief justification of the title-screening decision."),
        ("Full-text retrieval status", "Retrieved or reason why the full text could not be obtained."),
        ("Retrieval note", "Details of the retrieval attempt (publisher, paywall, error)."),
        ("Eligibility outcome", "Final outcome of the record in the review."),
        ("Full-text exclusion reason", "Summary of the content of reports excluded at full text."),
        ("BibTeX key", "Citation key of included studies in the manuscript reference list."),
    ])
    hoja(wb, "Screening log", ["Record ID", "Title", "Year", "Venue", "Database (retained record)",
                               "Research question(s) of origin", "DOI or URL", "Title-screening decision",
                               "Title-screening justification", "Full-text retrieval status",
                               "Retrieval note", "Eligibility outcome", "Full-text exclusion reason",
                               "BibTeX key"], filas, [9, 60, 7, 35, 14, 20, 40, 12, 55, 30, 35, 30, 55, 22])
    return wb, filas


def archivo_4():
    bd, titulo, descarga = registros()
    filas = []
    for n in sorted(bd, key=int):
        r = bd[n]
        d = descarga.get(n)
        if not d or RECUPERACION[d["Estado"]] != "Retrieved":
            continue
        incluido = r["Incluido para el análisis SI/NO)"] == "Si"
        filas.append([
            int(n), r["Clave BibTeX"] if incluido else "", r["Título original"], r["Año de la publicación"], r["Revista"],
            r["Q(Scimago)"] or "Unranked / conference", r["Acceso Abierto (Si - No)"].replace("Si", "Yes"),
            en(r["País donde se desarrollo la investigación"]), DISENO.get(r["Tipo de investigación"], r["Tipo de investigación"]),
            en(r["Objetivos"]), en(r["Participantes (Población o sujetos de investigación)"]), en(r["Técnicas / Instrumentos"]),
            en(r["Conclusiones"]), en(r["P1"]), en(r["P2"]), en(r["P3"]), en(r["P4"]), en(r["P5"]),
            "Included" if incluido else ("Excluded: no DOI" if n in SIN_DOI else "Excluded: no evidence for any research question"),
        ])
    wb = Workbook()
    readme(wb, "Additional file 4 — Data extraction", COMUN + [
        f"Data extracted from the {len(filas)} full-text reports assessed for eligibility.",
        f"Free-text fields were extracted by LLM agents with a fixed template (Section 3.4 of the manuscript). Language: {IDIOMA}.",
        "'Not applicable' means that the report gives no evidence for that research question.",
    ], [
        ("Record ID", "Identifier of the unique record (same as Additional file 3)."),
        ("BibTeX key", "Citation key in the manuscript reference list (included studies only)."),
        ("Title / Year / Venue", "Bibliographic data."),
        ("SCImago quartile", "SCImago Journal Rank 2025 quartile of the venue; conferences and unranked venues are marked."),
        ("Open access", "Open-access status (database export or OpenAlex); empty when unknown."),
        ("Country", "Country or countries of the authors' affiliations, separated by ';'."),
        ("Study design", "Technological development, experimental, literature review, case study, descriptive/exploratory or mixed methods."),
        ("Objectives", "General and specific objectives of the study."),
        ("Participants / datasets", "Population, sample, materials or datasets."),
        ("Techniques / instruments", "Software, algorithms, hardware, models and metrics used."),
        ("Conclusions", "Main conclusions of the study."),
        ("Evidence RQ1-RQ5", "Evidence the study gives for each research question, or 'Not applicable'."),
        ("Eligibility outcome", "Included in the synthesis, or excluded (no evidence for any research question, or no DOI)."),
    ])
    hoja(wb, "Data extraction", ["Record ID", "BibTeX key", "Title", "Year", "Venue", "SCImago quartile", "Open access",
                                 "Country", "Study design", "Objectives",
                                 "Participants / datasets", "Techniques / instruments",
                                 "Conclusions", "Evidence RQ1", "Evidence RQ2",
                                 "Evidence RQ3", "Evidence RQ4", "Evidence RQ5",
                                 "Eligibility outcome"],
         filas, [9, 22, 50, 7, 30, 12, 9, 16, 18, 50, 40, 50, 50, 45, 45, 45, 45, 45, 22])
    return wb, filas


def main():
    SALIDA.mkdir(parents=True, exist_ok=True)
    p = json.loads(STATS.read_text(encoding="utf-8"))["prisma"]

    wb1 = archivo_1()
    wb2, total = archivo_2()
    wb3, f3 = archivo_3()
    wb4, f4 = archivo_4()

    # Coherencia con el embudo PRISMA del manuscrito
    assert total == p["identificados_total"], (total, p["identificados_total"])
    assert len(f3) == p["registros_unicos_cribados"]
    assert sum(1 for f in f3 if f[7] == "Exclude") == p["excluidos_por_titulo"]
    assert sum(1 for f in f3 if f[9] == "Retrieved") == p["evaluados_texto_completo"] == len(f4)
    assert sum(1 for f in f3 if f[9].startswith("Not retrieved")) == p["no_recuperados_sin_pdf"]
    assert sum(1 for f in f3 if f[11] == "Included") == p["incluidos_finales"]
    assert sum(1 for f in f3 if f[11].startswith("Excluded at full text")) == p["excluidos_texto_completo_sin_evidencia"]

    for nombre, wb in [("Additional_file_1_PRISMA_2020_checklist.xlsx", wb1),
                       ("Additional_file_2_search_strategies.xlsx", wb2),
                       ("Additional_file_3_screening_and_selection.xlsx", wb3),
                       ("Additional_file_4_data_extraction.xlsx", wb4)]:
        wb.save(SALIDA / nombre)
        print(f"  {nombre}")
    print(f"Archivos adicionales en {SALIDA.relative_to(ROOT)} (coherentes con el embudo PRISMA: "
          f"{total} -> {len(f3)} -> {len(f4)} -> {p['incluidos_finales']}).")


if __name__ == "__main__":
    main()
