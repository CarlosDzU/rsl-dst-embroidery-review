#!/usr/bin/env python3
"""Valida los 16 lotes de extracción a texto completo y los consolida en Plantilla-BD.csv.

Validaciones por lote:
  · Existencia de cada cribado/lotes_extraccion_salida/lote_XX.csv.
  · Correspondencia exacta 1:1 de N° entre entrada y salida.
  · Presencia y contenido no vacío en: Objetivos, Participantes (Población o sujetos
    de investigación), Técnicas / Instrumentos, Conclusiones, P1, P2, P3, P4, P5.
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIR_IN = ROOT / "cribado" / "lotes_extraccion_entrada"
DIR_OUT = ROOT / "cribado" / "lotes_extraccion_salida"
BD_PATH = ROOT / "Plantilla-BD.csv"

COLS_EXTRACCION = [
    "Objetivos",
    "Participantes (Población o sujetos de investigación)",
    "Técnicas / Instrumentos",
    "Conclusiones",
    "P1",
    "P2",
    "P3",
    "P4",
    "P5",
]


def main():
    lotes_in = sorted(DIR_IN.glob("lote_*.csv"))
    if not lotes_in:
        print("Error: no hay lotes de entrada.", file=sys.stderr)
        sys.exit(1)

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
            cols = r.fieldnames or []
            faltan = [c for c in ["N°"] + COLS_EXTRACCION if c not in cols]
            if faltan:
                errores.append(f"{p_out.name}: faltan columnas {faltan}")
                continue
            rows_out = list(r)
        ns_out = [row["N°"].strip() for row in rows_out]
        if set(ns_in) != set(ns_out) or len(ns_in) != len(ns_out):
            errores.append(f"{p_out.name}: discrepancia de N° (in={len(ns_in)}, out={len(ns_out)})")
            continue
        for row in rows_out:
            n = row["N°"].strip()
            for c in COLS_EXTRACCION:
                if not (row[c] or "").strip():
                    errores.append(f"{p_out.name} N° {n}: celda vacía en '{c}'")
            por_n[n] = row

    if errores:
        print("VALIDACIÓN FALLIDA:", file=sys.stderr)
        for e in errores[:20]:
            print("  -", e, file=sys.stderr)
        sys.exit(1)

    with BD_PATH.open(encoding="utf-8-sig", newline="") as fh:
        r = csv.DictReader(fh)
        bcols = r.fieldnames
        brows = list(r)

    actualizados = 0
    for row in brows:
        n = row["N°"].strip()
        if n in por_n:
            src = por_n[n]
            for c in COLS_EXTRACCION:
                row[c] = src[c].strip()
            actualizados += 1

    with BD_PATH.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=bcols)
        w.writeheader()
        w.writerows(brows)

    print(f"Lotes validados: {len(lotes_in)} / {len(lotes_in)} (0 errores)")
    print(f"Filas actualizadas en Plantilla-BD.csv: {actualizados}")
    print("\nCobertura de preguntas (respuestas distintas de 'No aplica' sobre 125):")
    for p in ("P1", "P2", "P3", "P4", "P5"):
        con_resp = sum(1 for r in por_n.values() if r[p].strip().lower() != "no aplica")
        print(f"  {p}: {con_resp:>3} con evidencia | {len(por_n) - con_resp:>3} No aplica")


if __name__ == "__main__":
    main()
