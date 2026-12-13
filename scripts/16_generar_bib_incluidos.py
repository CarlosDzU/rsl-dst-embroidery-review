#!/usr/bin/env python3
"""Genera bibtex/todos_los_articulos.bib únicamente con los artículos incluidos.

Lee Plantilla-BD.csv (filas con 'Incluido para el análisis SI/NO)' == 'Si')
y extrae la entrada BibTeX correspondiente desde bibtex/{PG,PD1..PD5}.bib
usando 'Clave BibTeX'.
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BD_PATH = ROOT / "Plantilla-BD.csv"
BIB_DIR = ROOT / "bibtex"
SALIDA = BIB_DIR / "todos_los_articulos.bib"
BIB_FUENTES = ["PG.bib", "PD1.bib", "PD2.bib", "PD3.bib", "PD4.bib", "PD5.bib"]


def parse_bib_entries(text: str) -> dict:
    """Devuelve {cite_key: raw_entry} balanceando llaves."""
    entries = {}
    i = 0
    n = len(text)
    while i < n:
        at = text.find("@", i)
        if at == -1:
            break
        brace = text.find("{", at)
        if brace == -1:
            break
        header = text[at + 1 : brace].strip().lower()
        if header in ("comment", "preamble", "string"):
            # Avanzar hasta cerrar llave
            depth = 1
            j = brace + 1
            while j < n and depth > 0:
                if text[j] == "{":
                    depth += 1
                elif text[j] == "}":
                    depth -= 1
                j += 1
            i = j
            continue

        comma = text.find(",", brace + 1)
        if comma == -1:
            break
        key = text[brace + 1 : comma].strip()
        depth = 1
        j = brace + 1
        while j < n and depth > 0:
            if text[j] == "{":
                depth += 1
            elif text[j] == "}":
                depth -= 1
            j += 1
        raw = text[at:j].strip()
        if key and key not in entries:
            entries[key] = raw
        i = j
    return entries


def main():
    indice = {}
    for fname in BIB_FUENTES:
        p = BIB_DIR / fname
        if p.exists():
            ents = parse_bib_entries(p.read_text(encoding="utf-8", errors="ignore"))
            for k, v in ents.items():
                indice.setdefault(k, v)

    with BD_PATH.open(encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))

    incluidos = [r for r in rows if r["Incluido para el análisis SI/NO)"].strip().lower() == "si"]

    salidas = []
    faltantes = []
    usadas = set()

    for row in incluidos:
        claves = [c.strip() for c in row["Clave BibTeX"].split(";") if c.strip()]
        encontrada = None
        for c in claves:
            if c in indice:
                encontrada = (c, indice[c])
                break
        if encontrada:
            c, raw = encontrada
            if c not in usadas:
                salidas.append(raw)
                usadas.add(c)
        else:
            faltantes.append((row["N°"], row["Clave BibTeX"], row["Título original"][:60]))

    SALIDA.write_text("\n\n".join(salidas) + "\n", encoding="utf-8")

    print(f"Artículos incluidos en Plantilla-BD.csv: {len(incluidos)}")
    print(f"Entradas escritas en {SALIDA.relative_to(ROOT)}: {len(salidas)}")
    print(f"Faltantes: {len(faltantes)}")
    for f in faltantes[:10]:
        print("  -", f)


if __name__ == "__main__":
    main()
