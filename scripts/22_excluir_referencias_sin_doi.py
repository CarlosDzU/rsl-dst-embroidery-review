#!/usr/bin/env python3
"""Excluye de la síntesis los estudios incluidos que no tienen DOI (decisión de los autores, 2026-12-13).

Tras verificar los DOI de los 114 incluidos (ver protocolo-rsl.md, sección 17), tres estudios no tienen DOI:
  · N° 574  Zasornova202493   CEUR Workshop Proceedings (CEUR-WS no asigna DOI)
  · N° 692  Govindarajan2026  Transactions on Machine Learning Research (OpenReview, sin DOI)
  · N° 697  Ataei2026         Transactions on Machine Learning Research (OpenReview, sin DOI)

Marca 'Incluido por Resumen (Si - No)' = No e 'Incluido para el análisis SI/NO)' = No en Plantilla-BD.csv.
Es idempotente. Después se regeneran 16 → 17 → 20 → 18 → 21 (ver protocolo-rsl.md).
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BD = ROOT / "Plantilla-BD.csv"

SIN_DOI = {"574": "Zasornova202493", "692": "Govindarajan2026", "697": "Ataei2026"}
COLUMNAS = ("Incluido por Resumen (Si - No)", "Incluido para el análisis SI/NO)")


def main():
    with open(BD, encoding="utf-8-sig", newline="") as f:
        lector = csv.DictReader(f)
        campos = lector.fieldnames
        filas = list(lector)

    cambios = 0
    for fila in filas:
        if fila["N°"] in SIN_DOI:
            assert SIN_DOI[fila["N°"]] in fila["Clave BibTeX"], (fila["N°"], fila["Clave BibTeX"])
            for c in COLUMNAS:
                if fila[c] != "No":
                    fila[c] = "No"
                    cambios += 1
    encontrados = sum(1 for fila in filas if fila["N°"] in SIN_DOI)
    assert encontrados == len(SIN_DOI), encontrados

    with open(BD, "w", encoding="utf-8-sig", newline="") as f:
        escritor = csv.DictWriter(f, fieldnames=campos, lineterminator="\r\n")
        escritor.writeheader()
        escritor.writerows(filas)
    incluidos = sum(1 for fila in filas if fila["Incluido para el análisis SI/NO)"] == "Si")
    print(f"{len(SIN_DOI)} estudios sin DOI excluidos ({cambios} celdas cambiadas). Incluidos ahora: {incluidos}.")


if __name__ == "__main__":
    main()
