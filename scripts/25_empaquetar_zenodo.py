#!/usr/bin/env python3
"""Construye el paquete de replicación para Zenodo (un solo .zip; Zenodo admite 100 archivos por registro).

Ejecutar desde la raíz:  python3 scripts/25_empaquetar_zenodo.py
Salida:                  zenodo/rsl_dst_replication_package_v1.zip  (carpeta en .gitignore)

Incluye: README en inglés, protocolo, registro de búsquedas, base de la revisión SIN resúmenes, auditorías de
deduplicación/cribado/recuperación, salidas de los lotes de los agentes LLM, Additional files 1-4, estadísticas,
figuras, references.bib, los scripts del pipeline y reproduce/reproduce_prisma_counts.py (autónomo, solo
biblioteca estándar).
Excluye (derechos de autor o seguridad): resúmenes y sus traducciones, exports crudos de las bases, PDFs,
textos completos convertidos (articulos_txt/, lotes de entrada de extracción) y .env.
"""
import csv
import io
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOI = "10.5281/zenodo.25161933"
SALIDA = ROOT / "zenodo" / "rsl_dst_replication_package_v1.zip"
RAIZ_ZIP = "rsl_dst_replication_package"
HOME = str(Path.home())
COLUMNAS_EXCLUIDAS = {"Resumen", "Resumen Traducido (Si corresponde)"}

ARCHIVOS = {  # origen relativo a ROOT -> destino dentro del zip
    "protocolo-rsl.md": "protocol/review_protocol_es.md",
    "Plantilla-Busqueda.csv": "search/search_log.csv",
    "cribado/cribado_titulo.csv": "data/screening/title_screening.csv",
    "cribado/duplicados_auditoria.csv": "data/screening/deduplication_audit.csv",
    "cribado/estado_descarga_pdfs.csv": "data/screening/fulltext_retrieval_status.csv",
    "cribado/revistas_sin_scimago.csv": "data/screening/journals_without_scimago_match.csv",
    "manuscrito/datos/estadisticas_rsl.json": "analysis/review_statistics.json",
    "manuscrito/datos/traducciones_en.json": "analysis/machine_translations_es_en.json",
    "manuscrito/references.bib": "references/included_studies.bib",
    "manuscrito/foundations.bib": "references/methodological_references.bib",
}
CARPETAS = {  # carpeta origen, patrón -> carpeta destino
    ("manuscrito/archivos_adicionales", "*.xlsx"): "additional_files",
    ("manuscrito/figuras", "*.pdf"): "figures",
    ("manuscrito/figuras", "*.svg"): "figures",
    ("cribado/lotes_salida", "*.csv"): "data/agent_outputs/title_screening",
    ("cribado/lotes_extraccion_salida", "*.csv"): "data/agent_outputs/fulltext_extraction",
    ("cribado/lotes_metadatos_salida", "*.csv"): "data/agent_outputs/metadata_coding",
    ("scripts", "[0-9][0-9]_*.py"): "scripts",
}

README = f"""# Replication package — Technological instruments and generative AI for DST embroidery file generation: a systematic literature review

Authors: Carlos Alonso Díaz Uceda (ORCID 0009-0005-2685-1852) and Walter Manuel Cueva Chávez (ORCID 0000-0001-9660-6354),
School of Computer and Systems Engineering, Universidad Privada Antenor Orrego, Trujillo, Peru.

DOI: https://doi.org/{DOI}
Development repository (GitHub): https://github.com/CarlosDzU/rsl-dst-embroidery-review

This package contains the data, audit trails and scripts behind the systematic literature review (PRISMA 2020)
submitted to *Visual Computing for Industry, Biomedicine, and Art*. It documents the path from 1436 database records
to 791 unique records, 193 records sought in full text, 125 full texts assessed and 111 included studies.

## Contents

| Folder | Content |
|---|---|
| `additional_files/` | Additional files 1-4 of the article: PRISMA 2020 checklist, search strategies, screening and selection log (791 records), data extraction (125 full texts). English. |
| `search/search_log.csv` | The 26 executed queries: date, database, query string, filters, number of results, research question (PG = main question, PD1-PD5 = RQ1-RQ5). |
| `data/review_database.csv` | Review database (one row per unique record) with screening, eligibility and extraction fields. **Abstracts removed** (publishers' copyright). Spanish column names and content, see dictionary below. |
| `data/screening/` | Title-screening decisions, deduplication audit (645 removed duplicates), full-text retrieval status (193 candidates), journals without SCImago match. |
| `data/agent_outputs/` | Raw outputs of the LLM agent batches: title screening (27 batches), full-text extraction (16), metadata coding (16). |
| `analysis/` | Summary statistics used in the article; cache of the Spanish-to-English machine translations (Amazon Translate) used for Additional files 3-4. |
| `figures/` | Figures 1-3 of the article (PDF and SVG). |
| `references/` | BibTeX of the 111 included studies (all with DOI) and of the methodological references. |
| `protocol/review_protocol_es.md` | Review protocol as executed (Spanish): questions, query strings and filters per database, and every processing step. |
| `scripts/` | Python pipeline used in the review (01-26; step 19, which assembled the unpublished manuscript draft, is not included). Several steps need the raw database exports or full texts, which are not redistributed. |
| `reproduce/reproduce_prisma_counts.py` | Self-contained check (Python 3 standard library only) that recomputes the PRISMA flow counts from this package. |

## Reproducing the PRISMA counts

```
python3 reproduce/reproduce_prisma_counts.py
```

Run it from the package root. It prints each count of the flow diagram and checks it against the values reported in the article.

## Use of AI tools

Title screening, full-text extraction and metadata coding were performed by LLM agents (Gemini 4, Hydrogen and Neon
variants, in Google Antigravity); Claude Opus 5.5 (Anthropic) audited output formats. The authors spot-checked an
unrecorded set of randomly chosen articles. See Section 3.4 of the article. Agent outputs are provided unchanged in
`data/agent_outputs/`.

## Data dictionary of `data/review_database.csv` (main columns)

| Column | Meaning |
|---|---|
| `N°` | Record ID (same as Additional files 3-4) |
| `Año de la publicación` / `Título original` / `Revista` / `Autores` | Year / original title / venue / authors |
| `URL (doi)` / `BASE DE DATOS (SCOPUS-WOS-Etc)` | DOI or record URL / database of the retained record |
| `Pregunta (origen)` | Queries that retrieved the record (PG = main question, PD1-PD5 = RQ1-RQ5) |
| `Acceso Abierto (Si - No)` / `Pdf Accesible (Si - No)` | Open access / full text retrieved |
| `Q(Scimago)` | SCImago Journal Rank 2025 quartile |
| `Análisis del resumen` | Agent summary of the record's relevance (not the abstract itself) |
| `Incluido por Resumen (Si - No)` / `Incluido para el análisis SI/NO)` | Eligibility after full text / final inclusion |
| `País donde se desarrollo la investigación`, `Tipo de investigación`, `Objetivos`, `Participantes (...)`, `Técnicas / Instrumentos`, `Conclusiones` | Extracted data: country, study design, objectives, participants or datasets, techniques, conclusions |
| `P1`-`P5` | Evidence for RQ1-RQ5 (`No aplica` = not applicable) |
| `Clave BibTeX` | Citation key(s) |

## Not included

Abstracts and raw database exports (Scopus, Web of Science, ScienceDirect, IEEE CSDL terms of use), full texts of the
primary studies (copyright), the manuscript (under review) and credentials.

## Licence

Data and documentation: Creative Commons Attribution 4.0 International (CC BY 4.0). Scripts: MIT License.

## How to cite

Díaz Uceda, C. A., & Cueva Chávez, W. M. (2026). Replication package for: Technological instruments and generative AI
for DST embroidery file generation: a systematic literature review [Data set]. Zenodo. https://doi.org/{DOI}
"""

REPRODUCE = '''#!/usr/bin/env python3
"""Recomputes the PRISMA 2020 flow counts of the review from this package (Python 3 standard library only).
Run from the package root:  python3 reproduce/reproduce_prisma_counts.py
"""
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def read(path):
    with open(ROOT / path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


search = read("search/search_log.csv")
db = read("data/review_database.csv")
title = read("data/screening/title_screening.csv")
dedup = read("data/screening/deduplication_audit.csv")
retrieval = read("data/screening/fulltext_retrieval_status.csv")

decisions = Counter(r["Decisión"] for r in title)
status = Counter(r["Estado"] for r in retrieval)
retrieved = sum(v for k, v in status.items() if k.startswith("Descargado"))
included = [r for r in db if r["Incluido para el análisis SI/NO)"] == "Si"]
rq = {f"RQ{i}": sum(1 for r in included if r[f"P{i}"].strip().lower() not in ("", "no aplica")) for i in range(1, 6)}

counts = {
    "Records identified (26 queries)": (sum(int(r["Total de Resultados"]) for r in search), 1436),
    "Duplicates removed": (len(dedup), 645),
    "Unique records screened by title": (len(db), 791),
    "Excluded by title": (decisions["EXCLUIR"], 598),
    "Sought for retrieval (include + uncertain)": (decisions["INCLUIR"] + decisions["DUDA"], 193),
    "Not retrieved": (len(retrieval) - retrieved, 68),
    "Assessed in full text": (retrieved, 125),
    "Excluded after full text": (retrieved - len(included), 14),
    "Included studies": (len(included), 111),
    "RQ1 / RQ2 / RQ3 / RQ4 / RQ5": (tuple(rq.values()), (48, 42, 64, 43, 50)),
}
ok = True
for name, (value, expected) in counts.items():
    flag = "OK" if value == expected else "MISMATCH"
    ok &= value == expected
    print(f"{flag:8} {name}: {value} (article: {expected})")
print("Not retrieved by reason:", dict((k, v) for k, v in status.items() if not k.startswith("Descargado")))
print("All counts match the article." if ok else "Some counts do not match.")
raise SystemExit(0 if ok else 1)
'''


def base_sin_resumenes() -> bytes:
    with open(ROOT / "Plantilla-BD.csv", encoding="utf-8-sig", newline="") as f:
        lector = csv.DictReader(f)
        campos = [c for c in lector.fieldnames if c not in COLUMNAS_EXCLUIDAS]
        filas = [{c: r[c] for c in campos} for r in lector]
    buf = io.StringIO()
    escritor = csv.DictWriter(buf, fieldnames=campos, lineterminator="\r\n")
    escritor.writeheader()
    escritor.writerows(filas)
    return ("﻿" + buf.getvalue()).encode("utf-8")


def main():
    SALIDA.parent.mkdir(exist_ok=True)
    contenido = {"README.md": README.encode("utf-8"),
                 "reproduce/reproduce_prisma_counts.py": REPRODUCE.encode("utf-8"),
                 "data/review_database.csv": base_sin_resumenes()}
    for origen, destino in ARCHIVOS.items():
        contenido[destino] = (ROOT / origen).read_bytes()
    for (carpeta, patron), destino in CARPETAS.items():
        for p in sorted((ROOT / carpeta).glob(patron)):
            if p.name == "19_ensamblar_manuscrito.py":  # contiene el borrador inédito del manuscrito
                continue
            contenido[f"{destino}/{p.name}"] = p.read_bytes()
    # Rutas locales del autor -> marcador genérico (solo dentro del zip)
    for k, v in contenido.items():
        if k.endswith((".py", ".md")):
            contenido[k] = v.replace(f"{HOME}/Descargas/".encode(), b"<local-downloads>/")
    assert not any(HOME.encode() in v for v in contenido.values()), "Queda una ruta local en el paquete"
    assert not any(".env" in k or k.endswith(".pdf") and not k.startswith("figures/") for k in contenido)

    with zipfile.ZipFile(SALIDA, "w", zipfile.ZIP_DEFLATED) as z:
        for nombre, datos in sorted(contenido.items()):
            z.writestr(f"{RAIZ_ZIP}/{nombre}", datos)
    print(f"{SALIDA.relative_to(ROOT)}: {len(contenido)} archivos, {SALIDA.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
