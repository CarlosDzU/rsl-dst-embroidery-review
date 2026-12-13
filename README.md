# Technological instruments and generative AI for DST embroidery file generation: a systematic literature review

Data, audit trails and scripts of a PRISMA 2020 systematic literature review on software, algorithms, hardware and
generative AI for generating Tajima DST embroidery files, and on their effect on quality and production efficiency in
the textile industry, compared with traditional digitising.

**Authors:** Carlos Alonso Díaz Uceda ([ORCID](https://orcid.org/0009-0005-2685-1852)) and
Walter Manuel Cueva Chávez ([ORCID](https://orcid.org/0000-0001-9660-6354)),
School of Computer and Systems Engineering, Universidad Privada Antenor Orrego, Trujillo, Peru.

**Archived, citable version (Zenodo):** https://doi.org/10.5281/zenodo.25161933

The article is under review. The manuscript will be added to this repository after publication.

## Review in numbers

| Stage | Records |
|---|---|
| Identified in Scopus, Web of Science, ScienceDirect and IEEE CSDL (26 queries) | 1436 |
| Unique records after deduplication | 791 |
| Sought in full text (included or uncertain at title screening) | 193 |
| Full texts assessed | 125 |
| **Included studies** | **111** |

Research questions: one main question (MRQ, coded `PG`) and five specific questions (RQ1–RQ5, coded `PD1`–`PD5`)
on tools, quality and efficiency metrics, industrial contexts, interoperability limitations, and generative AI that
translates design specifications into machine-executable instructions.

## Repository layout

| Path | Content |
|---|---|
| `protocolo-rsl.md` | Review protocol as executed: questions, query strings and filters per database, and every processing step |
| `Plantilla-Busqueda.csv` | The 26 executed queries (date, database, string, filters, results) |
| `Plantilla-BD.csv` | Review database, one row per unique record, with screening, eligibility and extraction fields (**abstracts removed**) |
| `cribado/` | Deduplication audit, title-screening decisions, full-text retrieval status, LLM agent batch inputs and outputs |
| `manuscrito/archivos_adicionales/` | Additional files 1–4 of the article (PRISMA 2020 checklist, search strategies, screening log, data extraction), in English |
| `manuscrito/figuras/`, `manuscrito/datos/` | Figures and summary statistics of the article |
| `manuscrito/references.bib` | BibTeX of the 111 included studies (all with DOI) |
| `scripts/` | Numbered Python pipeline (`01_` … `26_`), each step described in `protocolo-rsl.md` |
| `templates/` | Empty data-collection templates |
| `AGENTS.md`, `.agents/` | Project hand-over notes and the agent skill used to run the review |

Most column names and free-text fields are in Spanish; Additional files 3–4 provide English versions.

## What is not in this repository, and why

To respect copyright and the databases' terms of use, the repository does **not** contain the full texts (PDF) of the
primary studies, their abstracts, or the raw exports of the bibliographic databases. The file `Plantilla-BD.csv` is
stored without its two abstract columns (see `scripts/26_filtro_git_sin_resumenes.py`). Scripts that need those
inputs (`01`–`08`, `10`–`16`, `24`) document how each step was done but cannot be re-run from this repository alone.
The PRISMA counts can be recomputed with `reproduce/reproduce_prisma_counts.py` in the Zenodo package.

## Use of AI tools

Title screening, full-text data extraction and metadata coding were performed by LLM agents (Gemini 4, Hydrogen and
Neon variants, in Google Antigravity) and checked 1:1 by scripts. Claude Opus 5.5 (Anthropic) audited output
formats. Titles, abstracts and free-text fields were machine-translated with Amazon Translate. The authors supervised
every stage and spot-checked the agents' outputs for several randomly chosen articles; the number and identity of the
checked articles were not recorded. Raw agent outputs are in `cribado/lotes_*salida/`.

## Licence

- Code (`scripts/`): MIT, see `LICENSE`.
- Data and documentation: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Bibliographic metadata of the primary studies (titles, authors, DOIs) belong to their publishers and are included
only to identify the studies.

## How to cite

Díaz Uceda, C. A., & Cueva Chávez, W. M. (2026). *Replication package for: Technological instruments and generative
AI for DST embroidery file generation: a systematic literature review* [Data set]. Zenodo.
https://doi.org/10.5281/zenodo.25161933
