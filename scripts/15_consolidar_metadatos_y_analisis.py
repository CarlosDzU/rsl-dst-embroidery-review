#!/usr/bin/env python3
"""Consolida País, Tipo de investigación, Análisis del resumen e Incluido por Resumen en Plantilla-BD.csv."""
import csv
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIR_IN = ROOT / "cribado" / "lotes_extraccion_entrada"
DIR_OUT = ROOT / "cribado" / "lotes_metadatos_salida"
BD_PATH = ROOT / "Plantilla-BD.csv"

COLS_META = [
    "País donde se desarrollo la investigación",
    "Tipo de investigación",
    "Análisis del resumen",
]


def main():
    lotes_in = sorted(DIR_IN.glob("lote_*.csv"))
    por_n = {}
    errores = []

    for p_in in lotes_in:
        p_out = DIR_OUT / p_in.name
        if not p_out.exists():
            errores.append(f"Falta {p_out.name}")
            continue
        with p_in.open(encoding="utf-8-sig", newline="") as fh:
            ns_in = [r["N°"].strip() for r in csv.DictReader(fh)]
        with p_out.open(encoding="utf-8-sig", newline="") as fh:
            r = csv.DictReader(fh)
            rows_out = list(r)
        ns_out = [row["N°"].strip() for row in rows_out]
        if set(ns_in) != set(ns_out) or len(ns_in) != len(ns_out):
            errores.append(f"{p_out.name}: discrepancia de N°")
            continue
        for row in rows_out:
            n = row["N°"].strip()
            for c in COLS_META:
                if not (row.get(c) or "").strip():
                    errores.append(f"{p_out.name} N° {n}: vacío en '{c}'")
            por_n[n] = row

    if errores:
        print("VALIDACIÓN FALLIDA:", file=sys.stderr)
        for e in errores[:20]:
            print("  -", e, file=sys.stderr)
        sys.exit(1)

    with BD_PATH.open(encoding="utf-8-sig", newline="") as fh:
        r = csv.DictReader(fh)
        cols = r.fieldnames
        rows = list(r)

    actualizados = 0
    for row in rows:
        n = row["N°"].strip()
        if n in por_n:
            src = por_n[n]
            for c in COLS_META:
                row[c] = src[c].strip()
            p_vals = [row[p].strip() for p in ("P1", "P2", "P3", "P4", "P5")]
            if all(p_vals):
                row["Incluido por Resumen (Si - No)"] = (
                    "Si" if any(v.lower() != "no aplica" for v in p_vals) else "No"
                )
            actualizados += 1

    with BD_PATH.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)

    inc = [row for row in rows if row["Incluido para el análisis SI/NO)"].strip().lower() == "si"]
    print(f"Lotes validados: {len(lotes_in)}/{len(lotes_in)} | Filas actualizadas: {actualizados}")
    print("Tipos de investigación (114 incluidos):", Counter(r["Tipo de investigación"] for r in inc))
    print("Top países (114 incluidos):", Counter(r["País donde se desarrollo la investigación"] for r in inc).most_common(10))
    print("Enlace Original (pdf) llenos en incluidos:", sum(1 for r in inc if r["Enlace Original (pdf)"].strip()), "/", len(inc))
    print("Incluido por Resumen en incluidos:", Counter(r["Incluido por Resumen (Si - No)"] for r in inc))


if __name__ == "__main__":
    main()
