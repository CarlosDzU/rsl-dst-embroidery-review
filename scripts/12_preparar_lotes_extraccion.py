#!/usr/bin/env python3
"""Empaqueta los 125 artículos de articulos_txt/ en lotes de 8 para extracción a texto completo.

Entrada:
  · articulos_pdf/indice_pdfs.csv (correspondencia Número ↔ N° Plantilla-BD)
  · articulos_txt/*.md

Salida:
  · cribado/lotes_extraccion_entrada/lote_XX.csv (8 artículos por lote)
  · Crea cribado/lotes_extraccion_salida/
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDICE_PATH = ROOT / "articulos_pdf" / "indice_pdfs.csv"
TXT_DIR = ROOT / "articulos_txt"
DIR_IN = ROOT / "cribado" / "lotes_extraccion_entrada"
DIR_OUT = ROOT / "cribado" / "lotes_extraccion_salida"
TAMANO_LOTE = 8


def main():
    DIR_IN.mkdir(parents=True, exist_ok=True)
    DIR_OUT.mkdir(parents=True, exist_ok=True)
    for viejo in DIR_IN.glob("lote_*.csv"):
        viejo.unlink()

    with INDICE_PATH.open(encoding="utf-8-sig", newline="") as fh:
        idx_rows = list(csv.DictReader(fh))

    registros = []
    for row in idx_rows:
        num = row["Número"].strip()
        n_bd = row["N° Plantilla-BD"].strip()
        stem = Path(row["Nombre nuevo"].strip()).stem
        md_path = TXT_DIR / f"{stem}.md"
        if not md_path.exists():
            raise FileNotFoundError(f"Falta Markdown: {md_path}")
        registros.append({
            "Número": num,
            "N°": n_bd,
            "Título original": row["Título original"],
            "Ruta MD": str(md_path),
        })

    total_lotes = 0
    for i, ini in enumerate(range(0, len(registros), TAMANO_LOTE), 1):
        bloque = registros[ini : ini + TAMANO_LOTE]
        dest = DIR_IN / f"lote_{i:02d}.csv"
        with dest.open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=["Número", "N°", "Título original", "Ruta MD"])
            w.writeheader()
            w.writerows(bloque)
        total_lotes = i

    print(f"Artículos empaquetados: {len(registros)} en {total_lotes} lotes (tamaño {TAMANO_LOTE}).")


if __name__ == "__main__":
    main()
