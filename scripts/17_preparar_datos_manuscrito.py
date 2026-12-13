#!/usr/bin/env python3
"""Prepara datos reproducibles, estadísticas PRISMA/bibliométricas y paquetes RQ1–RQ5 para el manuscrito.

Salidas:
  · manuscrito/references.bib (114 estudios primarios verificados 1:1, con '&' escapados fuera de URL/DOI)
  · manuscrito/datos/estadisticas_rsl.json
  · manuscrito/datos/rq1.md … manuscrito/datos/rq5.md
  · manuscrito/datos/resumen_corpus.md (tabla compacta de los 114 estudios para Overview e Indicadores)
"""
import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BD_PATH = ROOT / "Plantilla-BD.csv"
BUSQ_PATH = ROOT / "Plantilla-Busqueda.csv"
CT_PATH = ROOT / "cribado" / "cribado_titulo.csv"
BIB_IN = ROOT / "bibtex" / "todos_los_articulos.bib"

MANUSCRITO = ROOT / "manuscrito"
DATOS_DIR = MANUSCRITO / "datos"
REF_OUT = MANUSCRITO / "references.bib"


def parse_bib_keys(text: str) -> dict:
    entries = {}
    i, n = 0, len(text)
    while i < n:
        at = text.find("@", i)
        if at == -1:
            break
        brace = text.find("{", at)
        if brace == -1:
            break
        header = text[at + 1 : brace].strip().lower()
        depth, j = 1, brace + 1
        while j < n and depth > 0:
            if text[j] == "{":
                depth += 1
            elif text[j] == "}":
                depth -= 1
            j += 1
        if header not in ("comment", "preamble", "string"):
            comma = text.find(",", brace + 1)
            if comma != -1:
                key = text[brace + 1 : comma].strip()
                entries[key] = text[at:j].strip()
        i = j
    return entries


def escape_ampersands_bib(entry: str) -> str:
    """Escapa '&' no escapados en campos BibTeX excepto en líneas de url/doi."""
    lines = []
    for line in entry.splitlines():
        low = line.strip().lower()
        if low.startswith(("url", "doi")):
            lines.append(line)
        else:
            # Reemplazar &amp; primero, luego & sueltos no precedidos de \
            line = line.replace("&amp;", r"\&")
            line = re.sub(r"(?<!\\)&", r"\\&", line)
            lines.append(line)
    return "\n".join(lines)


def main():
    MANUSCRITO.mkdir(exist_ok=True)
    DATOS_DIR.mkdir(parents=True, exist_ok=True)

    bib_entries = parse_bib_keys(BIB_IN.read_text(encoding="utf-8"))

    with BD_PATH.open(encoding="utf-8-sig", newline="") as fh:
        all_rows = list(csv.DictReader(fh))
    with CT_PATH.open(encoding="utf-8-sig", newline="") as fh:
        ct_rows = list(csv.DictReader(fh))
    with BUSQ_PATH.open(encoding="utf-8-sig", newline="") as fh:
        busq_rows = list(csv.DictReader(fh))

    incluidos = [r for r in all_rows if r["Incluido para el análisis SI/NO)"].strip().lower() == "si"]
    evaluados_ft = [r for r in all_rows if r["Pdf Accesible (Si - No)"].strip().lower() == "si"]

    # Mapear 1:1 cada incluido a su clave BibTeX presente en todos_los_articulos.bib
    clave_por_n = {}
    clean_entries = []
    faltantes = []
    for r in incluidos:
        claves = [c.strip() for c in r["Clave BibTeX"].split(";") if c.strip()]
        hit = next((c for c in claves if c in bib_entries), None)
        if hit:
            clave_por_n[r["N°"]] = hit
            clean_entries.append(escape_ampersands_bib(bib_entries[hit]))
        else:
            faltantes.append(r["N°"])

    if faltantes or len(clave_por_n) != len(incluidos):
        raise RuntimeError(f"Error emparejamiento 1:1 BibTeX: faltantes={faltantes}")

    REF_OUT.write_text("\n\n".join(clean_entries) + "\n", encoding="utf-8")

    # Estadísticas PRISMA y bibliométricas
    por_bd_busq = Counter()
    por_px_busq = Counter()
    for b in busq_rows:
        bd_name = b.get("Base de datos", "").strip()
        px_name = b.get("PX", "").strip()
        tot = int(b.get("Total de Resultados", 0) or 0)
        por_bd_busq[bd_name] += tot
        por_px_busq[px_name] += tot

    ct_counts = Counter(r["Decisión"].strip() for r in ct_rows)

    anios = Counter(r["Año de la publicación"].strip() for r in incluidos)
    bds_inc = Counter(r["BASE DE DATOS (SCOPUS-WOS-Etc)"].strip() for r in incluidos)
    cuartiles = Counter((r["Q(Scimago)"].strip() or "Conference / Unranked") for r in incluidos)
    tipos = Counter(r["Tipo de investigación"].strip() for r in incluidos)
    oa_inc = Counter(r["Acceso Abierto (Si - No)"].strip() for r in incluidos)

    paises = Counter()
    for r in incluidos:
        for p in r["País donde se desarrollo la investigación"].split(";"):
            p = p.strip()
            if p and p.lower() != "no especificado":
                paises[p] += 1

    # Cobertura y matriz de co-ocurrencia P1–P5
    p_cols = ["P1", "P2", "P3", "P4", "P5"]
    tiene_p = {
        r["N°"]: [p for p in p_cols if r[p].strip() and r[p].strip().lower() != "no aplica"]
        for r in incluidos
    }
    p_counts = {p: sum(1 for v in tiene_p.values() if p in v) for p in p_cols}
    coocurrencia = {
        p1: {p2: sum(1 for v in tiene_p.values() if p1 in v and p2 in v) for p2 in p_cols}
        for p1 in p_cols
    }

    # Revistas más frecuentes entre incluidos
    revistas_inc = Counter(r["Revista"].strip() for r in incluidos)

    stats = {
        "prisma": {
            "identificados_total": sum(por_bd_busq.values()),
            "identificados_por_bd": dict(por_bd_busq),
            "duplicados_eliminados": sum(por_bd_busq.values()) - len(all_rows),
            "registros_unicos_cribados": len(all_rows),
            "excluidos_por_titulo": ct_counts["EXCLUIR"],
            "candidatos_buscados_texto_completo": ct_counts["INCLUIR"] + ct_counts["DUDA"],
            "candidatos_incluir_titulo": ct_counts["INCLUIR"],
            "candidatos_duda_titulo": ct_counts["DUDA"],
            "no_recuperados_sin_pdf": (ct_counts["INCLUIR"] + ct_counts["DUDA"]) - len(evaluados_ft),
            "evaluados_texto_completo": len(evaluados_ft),
            "excluidos_texto_completo_sin_evidencia": len(evaluados_ft) - len(incluidos),
            "incluidos_finales": len(incluidos),
        },
        "anios": dict(sorted(anios.items())),
        "bases_datos_incluidos": dict(bds_inc),
        "cuartiles_scimago": dict(cuartiles),
        "tipos_investigacion": dict(tipos),
        "acceso_abierto": dict(oa_inc),
        "top_paises_autores": paises.most_common(15),
        "top_revistas": revistas_inc.most_common(15),
        "cobertura_rqs": p_counts,
        "coocurrencia_rqs": coocurrencia,
        "claves_incluidos": [clave_por_n[r["N°"]] for r in incluidos],
    }

    (DATOS_DIR / "estadisticas_rsl.json").write_text(
        json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    # Exportar paquetes compactos por RQ (rq1.md .. rq5.md)
    rq_titles = {
        "P1": "RQ1 — Software, algorithms, and hardware for DST/embroidery file generation and optimization",
        "P2": "RQ2 — KPIs and quality metrics for precision and efficiency in computerized embroidery",
        "P3": "RQ3 — Industrial contexts (mass production, on-demand customization, haute couture) and outcomes",
        "P4": "RQ4 — Technological and interoperability limitations with legacy textile machinery",
        "P5": "RQ5 — Generative AI / LLMs translating design specifications into machine-executable instructions (DST, knitting, G-code, CAD)",
    }

    for idx, p in enumerate(p_cols, 1):
        sub = [r for r in incluidos if p in tiene_p[r["N°"]]]
        lines = [f"# {rq_titles[p]}\n", f"Total studies with evidence: **{len(sub)}**\n"]
        for r in sub:
            k = clave_por_n[r["N°"]]
            lines.append(
                f"## [{k}] (N° {r['N°']}, {r['Año de la publicación']}, {r['Tipo de investigación']}, {r['Q(Scimago)'] or 'Conf/NR'})\n"
                f"- **Title:** {r['Título original']}\n"
                f"- **Venue / Country:** {r['Revista']} | {r['País donde se desarrollo la investigación']}\n"
                f"- **Objectives:** {r['Objetivos']}\n"
                f"- **Techniques / Instruments:** {r['Técnicas / Instrumentos']}\n"
                f"- **Evidence for {p}:** {r[p]}\n"
                f"- **Conclusions:** {r['Conclusiones']}\n"
            )
        (DATOS_DIR / f"rq{idx}.md").write_text("\n".join(lines), encoding="utf-8")

    # Resumen compacto de los 114 para inventario de indicadores empíricos
    ind_lines = ["# Corpus summary for empirical indicators inventory (114 included studies)\n"]
    for r in incluidos:
        k = clave_por_n[r["N°"]]
        rqs = ", ".join(tiene_p[r["N°"]])
        ind_lines.append(
            f"- **[{k}]** ({r['Año de la publicación']}, {r['Tipo de investigación']}, RQs: {rqs}): "
            f"**Title:** {r['Título original']} | **Techniques/Metrics:** {r['Técnicas / Instrumentos']} | "
            f"**P2:** {r['P2']} | **P5:** {r['P5']}"
        )
    (DATOS_DIR / "indicadores_corpus.md").write_text("\n".join(ind_lines) + "\n", encoding="utf-8")

    print("Emparejamiento BibTeX 1:1 OK:", len(clave_por_n), "/ 114 (0 faltantes)")
    print("PRISMA:", stats["prisma"])
    print("Cobertura RQs:", p_counts)
    print("Cuartiles:", dict(cuartiles))
    print("Tipos:", dict(tipos))


if __name__ == "__main__":
    main()
