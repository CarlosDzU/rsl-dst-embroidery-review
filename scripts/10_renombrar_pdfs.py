#!/usr/bin/env python3
"""Renombra los PDF de articulos_pdf/ al formato "XX__nombre_del_articulo.pdf".

- Entrada: archivos "NNN - Título.pdf", donde NNN es el N° del artículo en Plantilla-BD.csv.
- XX: número correlativo (01, 02, …) según el orden de N° en Plantilla-BD.csv. Lleva al
  menos dos dígitos, y más si hay 100 o más archivos, para que el orden alfabético
  coincida con el numérico.
- nombre_del_articulo: "Título original" de Plantilla-BD.csv en snake_case (minúsculas,
  sin acentos ni signos, palabras unidas con "_"), recortado a MAX_CHARS caracteres.
- Trazabilidad: articulos_pdf/indice_pdfs.csv guarda, para cada PDF, el número nuevo,
  el N° de Plantilla-BD.csv, el nombre anterior, el nombre nuevo y el título completo.

Uso:
  python3 scripts/10_renombrar_pdfs.py             # simulación: muestra los cambios sin aplicarlos
  python3 scripts/10_renombrar_pdfs.py --aplicar   # renombra y escribe el índice
  python3 scripts/10_renombrar_pdfs.py --revertir  # vuelve a los nombres anteriores según el índice
"""
import csv
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PDFS = ROOT / "articulos_pdf"
BD = ROOT / "Plantilla-BD.csv"
INDICE = PDFS / "indice_pdfs.csv"
MAX_CHARS = 100
PATRON_ORIGINAL = re.compile(r"^(\d+) - .+\.pdf$", re.I)
COLS_INDICE = ["Número", "N° Plantilla-BD", "Nombre anterior", "Nombre nuevo", "Título original"]


def snake(titulo: str) -> str:
    t = unicodedata.normalize("NFKD", titulo)
    t = "".join(c for c in t if not unicodedata.combining(c)).lower()
    t = re.sub(r"[^a-z0-9]+", "_", t).strip("_")
    if len(t) > MAX_CHARS:  # cortar en el último "_" para no partir palabras
        t = t[:MAX_CHARS].rsplit("_", 1)[0]
    return t or "sin_titulo"


def revertir():
    if not INDICE.exists():
        sys.exit("No hay índice: no se puede revertir.")
    with INDICE.open(encoding="utf-8-sig", newline="") as fh:
        filas = list(csv.DictReader(fh))
    for f in filas:
        nuevo, anterior = PDFS / f["Nombre nuevo"], PDFS / f["Nombre anterior"]
        if nuevo.exists() and not anterior.exists():
            nuevo.rename(anterior)
    INDICE.unlink()
    print(f"Revertidos {len(filas)} archivos; índice eliminado.")


def main():
    if "--revertir" in sys.argv:
        return revertir()
    aplicar = "--aplicar" in sys.argv

    if INDICE.exists():
        sys.exit(f"{INDICE.relative_to(ROOT)} ya existe: los PDF ya fueron renombrados. "
                 "Usa --revertir antes de volver a ejecutar.")

    with BD.open(encoding="utf-8-sig", newline="") as fh:
        titulos = {r["N°"].strip(): r["Título original"] for r in csv.DictReader(fh)}

    pdfs, ignorados = [], []
    for f in PDFS.glob("*.pdf"):
        m = PATRON_ORIGINAL.match(f.name)
        n = str(int(m.group(1))) if m else None
        if n and n in titulos:
            pdfs.append((int(n), f))
        else:
            ignorados.append(f.name)
    if ignorados:
        sys.exit("Archivos sin N° válido de Plantilla-BD.csv (revisar antes de continuar):\n  "
                 + "\n  ".join(sorted(ignorados)))
    pdfs.sort()

    ancho = max(2, len(str(len(pdfs))))
    plan = []
    for i, (n, f) in enumerate(pdfs, 1):
        nuevo = f"{i:0{ancho}d}__{snake(titulos[str(n)])}.pdf"
        plan.append({"Número": f"{i:0{ancho}d}", "N° Plantilla-BD": n, "Nombre anterior": f.name,
                     "Nombre nuevo": nuevo, "Título original": titulos[str(n)]})

    nombres = [p["Nombre nuevo"] for p in plan]
    assert len(set(nombres)) == len(nombres), "nombres nuevos repetidos"

    for p in plan[:5] + ([{"Nombre anterior": "…", "Nombre nuevo": "…"}] if len(plan) > 6 else []) + plan[-1:]:
        print(f"  {p['Nombre anterior'][:60]:60} -> {p['Nombre nuevo']}")

    if not aplicar:
        print(f"\nSimulación: {len(plan)} archivos por renombrar. Ejecuta con --aplicar para hacerlo.")
        return

    for p in plan:
        (PDFS / p["Nombre anterior"]).rename(PDFS / p["Nombre nuevo"])
    with INDICE.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS_INDICE)
        w.writeheader()
        w.writerows(plan)
    print(f"\nRenombrados {len(plan)} archivos. Índice: {INDICE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
