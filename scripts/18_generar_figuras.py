#!/usr/bin/env python3
"""Genera las 3 figuras vectoriales en blanco y negro (SVG y PDF) para el manuscrito.

Cumple las normas de Visual Computing for Industry, Biomedicine, and Art (Springer Open):
  · Escala de grises de alto contraste con tramados (sin color).
  · Ancho estándar de página completa: 170 mm (6.69 in), líneas >= 0.6 pt.
  · Fuentes embebidas (pdf.fonttype=42, svg.fonttype='none'), Sentence case.
  · Sin título redundante dentro del gráfico (el título va en \\caption{} en LaTeX).
"""
import json
from pathlib import Path
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parent.parent
STATS_PATH = ROOT / "manuscrito" / "datos" / "estadisticas_rsl.json"
FIG_DIR = ROOT / "manuscrito" / "figuras"

mpl.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.5,
    "axes.titlesize": 9,
    "axes.labelsize": 8.5,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "legend.fontsize": 7.5,
    "pdf.fonttype": 42,
    "svg.fonttype": "none",
    "axes.linewidth": 0.7,
    "lines.linewidth": 1.1,
})

MM_TO_IN = 1.0 / 25.4
FULL_W = 170 * MM_TO_IN  # 6.693 in


def save_both(fig, stem: str):
    fig.savefig(FIG_DIR / f"{stem}.svg", bbox_inches="tight", pad_inches=0.06)
    fig.savefig(FIG_DIR / f"{stem}.pdf", bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


def draw_box(ax, x, y, w, h, text, fc="#ffffff", ec="#111111", lw=0.9, fontsize=7.6, bold_first=False):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.02,rounding_size=0.12",
        facecolor=fc, edgecolor=ec, linewidth=lw
    )
    ax.add_patch(box)
    if bold_first and "\n" in text:
        first, rest = text.split("\n", 1)
        ax.text(x + w / 2, y + h - 0.24, first, ha="center", va="top",
                fontsize=fontsize, fontweight="bold", color="#111111")
        ax.text(x + w / 2, y + h / 2 - 0.12, rest, ha="center", va="center",
                fontsize=fontsize - 0.3, color="#111111", linespacing=1.25)
    else:
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
                fontsize=fontsize, color="#111111", linespacing=1.25)


def draw_phase_bar(ax, x, y, w, h, label, fontsize=8.0):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.02,rounding_size=0.10",
        facecolor="#e5e5e5", edgecolor="#222222", linewidth=0.8
    )
    ax.add_patch(box)
    ax.text(x + w / 2, y + h / 2, label, ha="center", va="center",
            rotation=90, fontsize=fontsize, fontweight="bold", color="#111111")


SIN_DOI = 3  # estudios excluidos por no tener DOI (scripts/22_excluir_referencias_sin_doi.py)


def no_recuperados_por_motivo() -> dict:
    """Cuenta los candidatos sin texto completo por motivo desde cribado/estado_descarga_pdfs.csv."""
    import csv
    from collections import Counter
    with open(ROOT / "cribado" / "estado_descarga_pdfs.csv", encoding="utf-8-sig", newline="") as f:
        estados = Counter(r["Estado"] for r in csv.DictReader(f))
    return {k: estados.get(k, 0) for k in ("Sin acceso", "Faltante", "Bloqueado", "Error")}


def arrow(ax, x1, y1, x2, y2):
    ax.annotate(
        "", xy=(x2, y2), xytext=(x1, y1),
        arrowprops=dict(arrowstyle="-|>", color="#111111", lw=0.9, mutation_scale=10)
    )


def make_fig1_prisma(stats: dict):
    p = stats["prisma"]
    bd = p["identificados_por_bd"]

    fig, ax = plt.subplots(figsize=(FULL_W, 126 * MM_TO_IN))
    ax.set_xlim(0, 18.2)
    ax.set_ylim(0, 12.6)
    ax.set_aspect("equal")
    ax.axis("off")

    # Left phase bars
    draw_phase_bar(ax, 0.2, 9.6, 0.72, 2.7, "Identification", fontsize=6.8)
    draw_phase_bar(ax, 0.2, 2.6, 0.72, 6.7, "Screening")
    draw_phase_bar(ax, 0.2, 0.3, 0.72, 2.0, "Included")

    # Identification row
    id_text = (
        f"Records identified from databases (n = {p['identificados_total']})\n"
        f"IEEE CSDL (n = {bd.get('IEEE CSDL', 0)}) | ScienceDirect (n = {bd.get('ScienceDirect', 0)})\n"
        f"Scopus (n = {bd.get('Scopus', 0)}) | Web of Science (n = {bd.get('Web of Science', 0)})"
    )
    draw_box(ax, 1.2, 9.8, 7.9, 2.3, id_text, fc="#ffffff", fontsize=6.4, bold_first=True)

    dup_text = (
        f"Duplicate records removed (n = {p['duplicados_eliminados']})\n"
        f"Removed before screening:\n"
        f"DOI exact match (n = 620); title + year (n = 25)"
    )
    draw_box(ax, 10.1, 9.8, 7.8, 2.3, dup_text, fc="#f5f5f5", fontsize=6.4, bold_first=True)
    arrow(ax, 9.1, 10.95, 10.1, 10.95)

    # Screening row 1: Title screening
    scr_text = f"Unique records screened by title\n(n = {p['registros_unicos_cribados']})"
    draw_box(ax, 1.2, 7.7, 7.9, 1.45, scr_text, fc="#ffffff", fontsize=6.6)
    arrow(ax, 5.15, 9.8, 5.15, 9.15)

    excl_t = (
        f"Records excluded by title (n = {p['excluidos_por_titulo']})\n"
        f"Out-of-scope domains, non-fabrication LLMs,\n"
        f"non-technical textiles, trade announcements"
    )
    draw_box(ax, 10.1, 7.65, 7.8, 1.55, excl_t, fc="#f5f5f5", fontsize=6.3, bold_first=True)
    arrow(ax, 9.1, 8.42, 10.1, 8.42)

    # Screening row 2: Full-text retrieval
    ret_text = (
        f"Reports sought for retrieval (n = {p['candidatos_buscados_texto_completo']})\n"
        f"Direct include (n = {p['candidatos_incluir_titulo']}) + uncertain (n = {p['candidatos_duda_titulo']})"
    )
    draw_box(ax, 1.2, 5.45, 7.9, 1.55, ret_text, fc="#ffffff", fontsize=6.4, bold_first=True)
    arrow(ax, 5.15, 7.7, 5.15, 7.0)

    nr = no_recuperados_por_motivo()
    assert sum(nr.values()) == p["no_recuperados_sin_pdf"], (nr, p["no_recuperados_sin_pdf"])
    not_ret = (
        f"Reports not retrieved (n = {p['no_recuperados_sin_pdf']})\n"
        f"Paywalled / no publisher access (n = {nr['Sin acceso']});\n"
        f"2000–2009 trade items, no DOI (n = {nr['Faltante']});\n"
        f"Anti-bot block (n = {nr['Bloqueado']}); broken DOI/site (n = {nr['Error']})"
    )
    draw_box(ax, 10.1, 5.35, 7.8, 1.75, not_ret, fc="#f5f5f5", fontsize=6.2, bold_first=True)
    arrow(ax, 9.1, 6.22, 10.1, 6.22)

    # Screening row 3: Full-text eligibility
    elig_text = f"Reports assessed for eligibility\n(full-text extraction, n = {p['evaluados_texto_completo']})"
    draw_box(ax, 1.2, 3.05, 7.9, 1.55, elig_text, fc="#ffffff", fontsize=6.6)
    arrow(ax, 5.15, 5.45, 5.15, 4.6)

    excl_ft = (
        f"Excluded after full-text review (n = {p['excluidos_texto_completo_sin_evidencia']})\n"
        f"No evidence for RQ1–RQ5 (n = {p['excluidos_texto_completo_sin_evidencia'] - SIN_DOI});\n"
        f"no DOI (n = {SIN_DOI})"
    )
    draw_box(ax, 10.1, 3.05, 7.8, 1.55, excl_ft, fc="#f5f5f5", fontsize=6.3, bold_first=True)
    arrow(ax, 9.1, 3.82, 10.1, 3.82)

    # Included row
    inc_text = (
        f"Studies included in synthesis (n = {p['incluidos_finales']})\n"
        + "  |  ".join(f"RQ{i}: {stats['cobertura_rqs'][f'P{i}']}" for i in range(1, 6)) + "\n"
        f"(Studies may address multiple research questions)"
    )
    draw_box(ax, 1.2, 0.45, 16.7, 1.75, inc_text, fc="#e9e9e9", lw=1.3, fontsize=6.8, bold_first=True)
    arrow(ax, 5.15, 3.05, 5.15, 2.2)

    save_both(fig, "fig1_prisma")


def make_fig2_temporal_cuartiles(stats: dict):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(FULL_W, 74 * MM_TO_IN), gridspec_kw={"width_ratios": [1.2, 1.0]})

    # Panel (a): Publication years + cumulative line
    years = sorted(stats["anios"].keys(), key=int)
    counts = [stats["anios"][y] for y in years]
    cum = []
    s = 0
    for c in counts:
        s += c
        cum.append(s)

    x = range(len(years))
    bars = ax1.bar(x, counts, color="#4d4d4d", edgecolor="#111111", linewidth=0.6, width=0.72, label="Annual count")
    ax1.set_xticks(list(x))
    ax1.set_xticklabels(years, rotation=55, ha="right", fontsize=6.5)
    ax1.set_ylabel("Annual studies (n)")
    ax1.set_xlabel("Publication year")
    ax1.set_ylim(0, max(counts) * 1.18)
    ax1.grid(axis="y", linestyle=":", color="#bbbbbb", linewidth=0.5)
    ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False)

    for xi, c in zip(x, counts):
        if c >= 10:
            ax1.text(xi, c - 2.6, str(c), ha="center", va="top", fontsize=6.5, color="#ffffff", fontweight="bold")

    ax1_r = ax1.twinx()
    ax1_r.plot(x, cum, color="#111111", linestyle="--", marker="o", markersize=2.8, linewidth=1.0, label="Cumulative")
    ax1_r.set_ylabel("Cumulative studies (n)")
    ax1_r.set_ylim(0, 128)
    ax1_r.spines["top"].set_visible(False)

    h1, l1 = ax1.get_legend_handles_labels()
    h2, l2 = ax1_r.get_legend_handles_labels()
    ax1.legend(h1 + h2, l1 + l2, loc="upper left", frameon=True, facecolor="white", edgecolor="#cccccc")
    ax1.text(-0.14, 1.04, "(a)", transform=ax1.transAxes, fontsize=9, fontweight="bold")

    # Panel (b): Study design and SCImago quartiles stacked/grouped -> clean horizontal bars of study designs + inset or 2 groups
    design_map = {
        "Desarrollo tecnológico": "Technological dev.",
        "Experimental": "Experimental",
        "Revisión de literatura": "Literature review",
        "Estudio de caso": "Case study",
        "Descriptiva / Exploratoria": "Descriptive / expl.",
        "Mixta": "Mixed methods",
    }
    q_order = ["Q1", "Q2", "Q3", "Q4", "Conference / Unranked"]
    q_labels = ["Q1 journal", "Q2 journal", "Q3 journal", "Q4 journal", "Conference / unranked"]
    q_vals = [stats["cuartiles_scimago"].get(q, 0) for q in q_order]
    hatches = ["", "///", "...", "xxx", "---"]
    greys = ["#222222", "#666666", "#999999", "#cccccc", "#eeeeee"]

    y_pos = range(len(q_labels))
    bars2 = ax2.barh(y_pos, q_vals, color=greys, edgecolor="#111111", linewidth=0.7, height=0.62)
    for b, h in zip(bars2, hatches):
        b.set_hatch(h)
    ax2.set_yticks(list(y_pos))
    ax2.set_yticklabels(q_labels, fontsize=7.5)
    ax2.invert_yaxis()
    ax2.set_xlabel("Included studies (n)")
    ax2.set_xlim(0, max(q_vals) * 1.24)
    ax2.grid(axis="x", linestyle=":", color="#bbbbbb", linewidth=0.5)
    ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    for yi, v in zip(y_pos, q_vals):
        pct = 100.0 * v / stats["prisma"]["incluidos_finales"]
        ax2.text(v + 1.0, yi, f"{v} ({pct:.1f}%)", va="center", ha="left", fontsize=7.2, color="#111111")
    ax2.text(-0.22, 1.04, "(b)", transform=ax2.transAxes, fontsize=9, fontweight="bold")

    fig.tight_layout(w_pad=2.0)
    save_both(fig, "fig2_temporal_cuartiles")


def make_fig3_coocurrencia_paises(stats: dict):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(FULL_W, 74 * MM_TO_IN), gridspec_kw={"width_ratios": [1.0, 1.15]})

    # Panel (a): RQ1–RQ5 co-occurrence heatmap in greyscale
    p_cols = ["P1", "P2", "P3", "P4", "P5"]
    rq_labels = ["RQ1", "RQ2", "RQ3", "RQ4", "RQ5"]
    mat = [[stats["coocurrencia_rqs"][p1][p2] for p2 in p_cols] for p1 in p_cols]
    vmax = max(max(row) for row in mat)

    im = ax1.imshow(mat, cmap="Greys", vmin=0, vmax=vmax * 1.05, aspect="equal")
    ax1.set_xticks(range(5))
    ax1.set_xticklabels(rq_labels, fontsize=7.8)
    ax1.set_yticks(range(5))
    ax1.set_yticklabels(rq_labels, fontsize=7.8)
    ax1.set_xlabel("Research question")
    ax1.set_ylabel("Research question")

    for i in range(5):
        for j in range(5):
            val = mat[i][j]
            color = "#ffffff" if val > vmax * 0.55 else "#111111"
            weight = "bold" if i == j else "normal"
            ax1.text(j, i, str(val), ha="center", va="center", color=color, fontsize=8.0, fontweight=weight)

    ax1.text(-0.18, 1.05, "(a)", transform=ax1.transAxes, fontsize=9, fontweight="bold")

    # Panel (b): Top 10 author countries (English labels)
    country_en = {
        "China": "China",
        "Estados Unidos": "United States",
        "Alemania": "Germany",
        "Polonia": "Poland",
        "Corea del Sur": "South Korea",
        "Reino Unido": "United Kingdom",
        "Serbia": "Serbia",
        "Croacia": "Croatia",
        "España": "Spain",
        "Estonia": "Estonia",
        "Rumania": "Romania",
        "Rumanía": "Romania",
        "India": "India",
        "Japón": "Japan",
        "Italia": "Italy",
        "Suiza": "Switzerland",
        "Francia": "France",
        "Canadá": "Canada",
        "Austria": "Austria",
        "Suecia": "Sweden",
        "Turquía": "Turkey",
    }
    top10 = stats["top_paises_autores"][:10]
    labels = [country_en.get(c, c) for c, _ in top10]
    vals = [v for _, v in top10]

    y = range(len(labels))
    ax2.barh(y, vals, color="#555555", edgecolor="#111111", linewidth=0.65, height=0.65)
    ax2.set_yticks(list(y))
    ax2.set_yticklabels(labels, fontsize=7.5)
    ax2.invert_yaxis()
    ax2.set_xlabel("Author-affiliated studies (n)")
    ax2.set_xlim(0, max(vals) * 1.2)
    ax2.grid(axis="x", linestyle=":", color="#bbbbbb", linewidth=0.5)
    ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    for yi, v in zip(y, vals):
        ax2.text(v + 0.5, yi, str(v), va="center", ha="left", fontsize=7.5, color="#111111")
    ax2.text(-0.22, 1.05, "(b)", transform=ax2.transAxes, fontsize=9, fontweight="bold")

    fig.tight_layout(w_pad=2.2)
    save_both(fig, "fig3_coocurrencia_paises")


def main():
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    stats = json.loads(STATS_PATH.read_text(encoding="utf-8"))
    make_fig1_prisma(stats)
    make_fig2_temporal_cuartiles(stats)
    make_fig3_coocurrencia_paises(stats)
    print("Figuras generadas en manuscrito/figuras/:")
    for p in sorted(FIG_DIR.glob("*")):
        print(" ", p.name, f"({p.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
