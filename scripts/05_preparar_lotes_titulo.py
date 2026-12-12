#!/usr/bin/env python3
"""Divide Plantilla-BD.csv en lotes de ~30 registros para el cribado por título.

Entrada:
  · Plantilla-BD.csv (791 registros únicos).

Salida:
  · cribado/lotes_entrada/lote_XX.csv (solo N°, Título original, Revista,
    Año de la publicación y Pregunta (origen); sin resúmenes).
  · Crea también cribado/lotes_salida/ para las decisiones de los agentes.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENTRADA = ROOT / "Plantilla-BD.csv"
DIR_ENTRADA = ROOT / "cribado" / "lotes_entrada"
DIR_SALIDA = ROOT / "cribado" / "lotes_salida"
TAMANO_LOTE = 30
COLS_SALIDA = [
    "N°",
    "Título original",
    "Revista",
    "Año de la publicación",
    "Pregunta (origen)",
]


def main():
    DIR_ENTRADA.mkdir(parents=True, exist_ok=True)
    DIR_SALIDA.mkdir(parents=True, exist_ok=True)

    # Limpiar lotes previos en lotes_entrada para evitar residuos si cambia el tamaño
    for viejo in DIR_ENTRADA.glob("lote_*.csv"):
        viejo.unlink()

    with ENTRADA.open(encoding="utf-8-sig", newline="") as fh:
        r = csv.DictReader(fh)
        faltantes = [c for c in COLS_SALIDA if c not in (r.fieldnames or [])]
        if faltantes:
            raise ValueError(f"Columnas faltantes en {ENTRADA.name}: {faltantes}")
        filas = [{c: fila[c] for c in COLS_SALIDA} for fila in r]

    total_lotes = 0
    for idx, inicio in enumerate(range(0, len(filas), TAMANO_LOTE), 1):
        bloque = filas[inicio : inicio + TAMANO_LOTE]
        destino = DIR_ENTRADA / f"lote_{idx:02d}.csv"
        with destino.open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=COLS_SALIDA)
            w.writeheader()
            w.writerows(bloque)
        total_lotes = idx

    print(f"Registros leídos: {len(filas)}")
    print(f"Tamaño de lote: {TAMANO_LOTE}")
    print(f"Lotes generados: {total_lotes} en {DIR_ENTRADA.relative_to(ROOT)}")
    if total_lotes:
        ultimo = len(filas) - (total_lotes - 1) * TAMANO_LOTE
        print(f"Distribución: {total_lotes - 1} lotes de {TAMANO_LOTE} y 1 lote de {ultimo}")


if __name__ == "__main__":
    main()
