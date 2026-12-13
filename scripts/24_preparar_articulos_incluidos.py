#!/usr/bin/env python3
"""Reúne en articulos_incluidos/ los PDF de los estudios incluidos y un .bib para Zotero.

Ejecutar desde la raíz:  python3 scripts/24_preparar_articulos_incluidos.py

  · articulos_incluidos/*.pdf: enlaces duros a articulos_pdf/ (no ocupan espacio extra) de los registros
    con 'Incluido para el análisis SI/NO)' = Si; mismo nombre XXX__titulo.pdf. Para NotebookLM.
  · articulos_incluidos/articulos_incluidos.bib: para importar en Zotero. Parte de manuscrito/references.bib
    (mismas claves que el manuscrito, metadatos limpios) y añade `abstract` y `keywords` desde
    bibtex/todos_los_articulos.bib, y `file` con la ruta absoluta del PDF para que Zotero lo adjunte.
La carpeta está en .gitignore: los PDF ya están versionados en articulos_pdf/.
Rehace la carpeta desde cero en cada ejecución.
"""
import csv
import os
import re
import shutil
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SALIDA = ROOT / "articulos_incluidos"
INDICE = ROOT / "articulos_pdf" / "indice_pdfs.csv"
BD = ROOT / "Plantilla-BD.csv"
REFS = ROOT / "manuscrito" / "references.bib"
BIB_COMPLETO = ROOT / "bibtex" / "todos_los_articulos.bib"


def leer_csv(ruta: Path) -> list[dict]:
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def ascii_clave(clave: str) -> str:
    return unicodedata.normalize("NFKD", clave).encode("ascii", "ignore").decode()


def entradas(texto: str) -> dict:
    """{clave: texto de la entrada} para un .bib (llaves balanceadas)."""
    res = {}
    for m in re.finditer(r"@\w+\s*\{\s*([^,\s]+)\s*,", texto):
        prof, j = 1, texto.index("{", m.start()) + 1
        while prof:
            prof += {"{": 1, "}": -1}.get(texto[j], 0)
            j += 1
        res[m.group(1)] = texto[m.start():j]
    return res


def campo(entrada: str, nombre: str) -> str:
    m = re.search(rf"\b{nombre}\s*=\s*\{{", entrada, re.I)
    if not m:
        return ""
    prof, j = 1, m.end()
    while prof:
        prof += {"{": 1, "}": -1}.get(entrada[j], 0)
        j += 1
    return entrada[m.end():j - 1].strip()


def main():
    bd = {r["N°"]: r for r in leer_csv(BD)}
    pdf_por_n = {r["N° Plantilla-BD"]: r["Nombre nuevo"] for r in leer_csv(INDICE)}
    incluidos = [n for n, r in bd.items() if r["Incluido para el análisis SI/NO)"] == "Si"]
    faltan = [n for n in incluidos if n not in pdf_por_n]
    assert not faltan, f"Incluidos sin PDF: {faltan}"

    refs = entradas(REFS.read_text(encoding="utf-8"))
    completo = {ascii_clave(k): v for k, v in entradas(BIB_COMPLETO.read_text(encoding="utf-8")).items()}

    if SALIDA.exists():
        shutil.rmtree(SALIDA)
    SALIDA.mkdir()
    bib = []
    for n in sorted(incluidos, key=int):
        origen = ROOT / "articulos_pdf" / pdf_por_n[n]
        destino = SALIDA / origen.name
        os.link(origen, destino)
        claves = [ascii_clave(c.strip()) for c in bd[n]["Clave BibTeX"].split(";") if c.strip()]
        clave = next(c for c in claves if c in refs)
        entrada = refs[clave].rstrip().rstrip("}").rstrip().rstrip(",")
        extra = completo.get(clave, "")
        for nombre in ("abstract", "keywords"):
            valor = campo(extra, nombre) or campo(extra, "author_keywords" if nombre == "keywords" else nombre)
            if valor:
                entrada += f",\n  {nombre} = {{{valor}}}"
        entrada += f",\n  file = {{Full Text PDF:{destino.resolve()}:application/pdf}}\n}}\n"
        bib.append(entrada)

    (SALIDA / "articulos_incluidos.bib").write_text("\n".join(bib), encoding="utf-8")
    print(f"{len(incluidos)} PDF enlazados y {len(bib)} entradas BibTeX en {SALIDA.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
