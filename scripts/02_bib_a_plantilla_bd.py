#!/usr/bin/env python3
"""Vuelca los .bib consolidados por pregunta (bibtex/PG.bib, PD1..PD5.bib) en Plantilla-BD.csv.

- Usa las columnas de templates/Plantilla-BD.csv y añade al final dos columnas de
  trazabilidad: "Pregunta (origen)" y "Clave BibTeX".
- Una fila por entrada BibTeX, sin deduplicar (la deduplicación es un paso posterior).
- La base de datos de cada entrada se toma de los comentarios "% ===== Fuente: <base>/..."
  que escribe 01_concatenar_bibtex.py.
- Se llenan solo los campos que existen en el .bib; el resto (traducciones, Scimago,
  país, extracción a texto completo, P1-P5...) queda vacío para pasos posteriores.
- No sobrescribe un Plantilla-BD.csv existente (puede tener ediciones manuales) salvo con --forzar.
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BIB = ROOT / "bibtex"
PLANTILLA = ROOT / "templates" / "Plantilla-BD.csv"
SALIDA = ROOT / "Plantilla-BD.csv"
PREGUNTAS = ["PG", "PD1", "PD2", "PD3", "PD4", "PD5"]
NOMBRE_BASE = {
    "scopus": "Scopus",
    "wos": "Web of Science",
    "sciencedirect": "ScienceDirect",
    "ieee": "IEEE CSDL",
}
# Bases cuya búsqueda se ejecutó con filtro Open Access (ver protocolo-rsl.md).
BASES_FILTRO_OA = {"wos", "sciencedirect"}
COLS_EXTRA = ["Pregunta (origen)", "Clave BibTeX"]

LATEX = {
    r"\&": "&", r"\%": "%", r"\_": "_", r"\$": "$", r"\#": "#",
    "--": "–", "``": '"', "''": '"',
}
ACENTOS = {"'": "́", "`": "̀", "^": "̂", '"': "̈", "~": "̃", "c": "̧"}


# --------------------------------------------------------------------------- parser
def leer_valor(t: str, i: int) -> tuple[str, int]:
    """Lee un valor {..}, ".." o literal desde t[i]; devuelve (valor, índice siguiente)."""
    while t[i].isspace():
        i += 1
    if t[i] == "{":
        prof, j = 0, i
        while j < len(t):
            if t[j] == "{" and t[j - 1] != "\\":
                prof += 1
            elif t[j] == "}" and t[j - 1] != "\\":
                prof -= 1
                if prof == 0:
                    return t[i + 1:j], j + 1
            j += 1
        raise ValueError("llave sin cerrar")
    if t[i] == '"':
        j = i + 1
        while t[j] != '"' or t[j - 1] == "\\":
            j += 1
        return t[i + 1:j], j + 1
    m = re.match(r"[^,}\s]+", t[i:])
    return m.group(0), i + m.end()


def parsear_entradas(t: str):
    """Devuelve (tipo, clave, {campo: valor}) por entrada, en orden."""
    for m in re.finditer(r"^\s*@(\w+)\s*\{\s*([^,\s]*)\s*,", t, re.M):
        tipo, clave, i, campos = m.group(1).lower(), m.group(2), m.end(), {}
        while True:
            fm = re.match(r"\s*([A-Za-z][\w-]*)\s*=\s*", t[i:])
            if not fm:
                break
            valor, i = leer_valor(t, i + fm.end())
            campos[fm.group(1).lower()] = valor
            sm = re.match(r"\s*,?", t[i:])
            i += sm.end()
        yield tipo, clave, campos


# --------------------------------------------------------------------------- limpieza
def limpiar(v: str) -> str:
    v = v or ""
    # Acentos LaTeX: {\'e}, \'{e}, \'e
    v = re.sub(r"\{?\\([\'`^\"~c])\{?([A-Za-z])\}?\}?",
               lambda m: m.group(2) + ACENTOS[m.group(1)], v)
    for a, b in LATEX.items():
        v = v.replace(a, b)
    v = v.replace("{", "").replace("}", "")
    import unicodedata
    return unicodedata.normalize("NFC", re.sub(r"\s+", " ", v)).strip()


def doi_url(campos: dict) -> str:
    doi = limpiar(campos.get("doi", ""))
    doi = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:\s*)", "", doi, flags=re.I)
    if doi:
        return f"https://doi.org/{doi}"
    return limpiar(campos.get("url", ""))


def acceso_abierto(base: str, campos: dict) -> str:
    if base in BASES_FILTRO_OA:
        return "Si"
    if base == "scopus":
        return "Si" if "open access" in campos.get("note", "").lower() else "No"
    return ""  # IEEE CSDL: el export no informa acceso abierto


def autores(campos: dict) -> str:
    a = limpiar(campos.get("author", ""))
    return "; ".join(x.strip() for x in re.split(r"\s+and\s+", a) if x.strip())


# --------------------------------------------------------------------------- main
def main():
    if SALIDA.exists() and "--forzar" not in sys.argv:
        sys.exit(f"{SALIDA.name} ya existe y puede tener ediciones manuales. "
                 "Usa --forzar para regenerarlo desde cero.")

    with PLANTILLA.open(encoding="utf-8-sig", newline="") as fh:
        cols = next(csv.reader(fh))
    c = {k: next(x for x in cols if x.startswith(k)) for k in [
        "N°", "Año", "URL (doi)", "BASE DE DATOS", "Título original", "Acceso Abierto",
        "Resumen", "Revista", "Autores"]}

    filas = []
    for px in PREGUNTAS:
        f = BIB / f"{px}.bib"
        texto = f.read_text(encoding="utf-8-sig")
        # Trocear por los comentarios de fuente para saber la base de cada bloque.
        trozos = re.split(r"^% ===== Fuente: (\w+)/\S+ .*=====\s*$", texto, flags=re.M)
        for base, bloque in zip(trozos[1::2], trozos[2::2]):
            for _tipo, clave, campos in parsear_entradas(bloque):
                fila = dict.fromkeys(cols + COLS_EXTRA, "")
                fila.update({
                    c["Año"]: limpiar(campos.get("year", "")),
                    c["URL (doi)"]: doi_url(campos),
                    c["BASE DE DATOS"]: NOMBRE_BASE.get(base, base),
                    c["Título original"]: limpiar(campos.get("title", "")),
                    c["Acceso Abierto"]: acceso_abierto(base, campos),
                    c["Resumen"]: limpiar(campos.get("abstract", "")),
                    c["Revista"]: limpiar(campos.get("journal") or campos.get("booktitle", "")),
                    c["Autores"]: autores(campos),
                    "Pregunta (origen)": px,
                    "Clave BibTeX": clave,
                })
                filas.append(fila)

    for n, fila in enumerate(filas, 1):
        fila[c["N°"]] = n

    with SALIDA.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols + COLS_EXTRA)
        w.writeheader()
        w.writerows(filas)

    print(f"{SALIDA.relative_to(ROOT)}: {len(filas)} filas")
    for px in PREGUNTAS:
        sub = [x for x in filas if x["Pregunta (origen)"] == px]
        por_base = {}
        for x in sub:
            por_base[x[c["BASE DE DATOS"]]] = por_base.get(x[c["BASE DE DATOS"]], 0) + 1
        print(f"  {px}: {len(sub)}  {por_base}")


if __name__ == "__main__":
    main()
