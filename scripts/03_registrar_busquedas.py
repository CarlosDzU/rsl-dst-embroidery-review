#!/usr/bin/env python3
"""Registra las búsquedas ejecutadas (PX × BD) en Plantilla-Busqueda.csv.

- Query y filtros: se leen de protocolo-rsl.md (sección 3). En cada bloque de base,
  la query es el bloque de código (o los campos de ScienceDirect) y el filtro es la
  línea "**Filtro(s) aplicado(s) (ejecutada):** ...".
- Total de resultados: se cuentan las entradas de bibtex/<bd>/{PX}*.bib.
  · IEEE CSDL: {PX}-A/B/C son partes del export de una misma búsqueda → se suman.
  · ScienceDirect PD5: -A/-B/-C son sub-búsquedas distintas → una fila por cada una
    (si no hay archivo, la sub-búsqueda dio 0 resultados).
- Fecha de búsqueda: fecha de modificación del archivo exportado (aproximación a la
  fecha de descarga). Si no hay archivo, se usa la de la otra parte de la misma búsqueda.
"""
import csv
import re
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROTOCOLO = ROOT / "protocolo-rsl.md"
BIB = ROOT / "bibtex"
PLANTILLA = ROOT / "templates" / "Plantilla-Busqueda.csv"
SALIDA = ROOT / "Plantilla-Busqueda.csv"
PREGUNTAS = ["PG", "PD1", "PD2", "PD3", "PD4", "PD5"]
BASES = [  # (encabezado en el protocolo, carpeta, nombre en la plantilla)
    ("Scopus", "scopus", "Scopus"),
    ("Web of Science", "wos", "Web of Science"),
    ("ScienceDirect", "sciencedirect", "ScienceDirect"),
    ("IEEE CSDL", "ieee", "IEEE CSDL"),
]


def limpiar_md(s: str) -> str:
    s = re.sub(r"[`*_]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def bloques_protocolo() -> dict:
    """{(PX, carpeta): texto del bloque de esa base dentro de la sección de PX}."""
    t = PROTOCOLO.read_text(encoding="utf-8")
    sec3 = t.split("## 3.", 1)[1].split("\n## 4.", 1)[0]
    out = {}
    for sec in re.split(r"^### ", sec3, flags=re.M)[1:]:
        px = sec.split(" ", 1)[0]
        partes = re.split(r"^\*\*(Scopus|Web of Science|ScienceDirect|IEEE CSDL)\b[^\n]*\n", sec, flags=re.M)
        for nombre, cuerpo in zip(partes[1::2], partes[2::2]):
            carpeta = next(c for n, c, _ in BASES if n == nombre)
            out[(px, carpeta)] = cuerpo
    return out


def filtro(cuerpo: str) -> str:
    m = re.search(r"^- \*\*Filtros? aplicados? \(ejecutada\):\*\* (.+)$", cuerpo, re.M)
    f = limpiar_md(m.group(1)) if m else ""
    return "Ninguno" if f.lower().rstrip(".") == "ninguno" else f


def queries(cuerpo: str, carpeta: str) -> dict:
    """{sufijo de sub-búsqueda ('' si es única): query}."""
    code = re.search(r"```\n(.+?)\n```", cuerpo, re.S)
    if code:
        return {"": code.group(1).strip()}
    if carpeta != "sciencedirect":
        return {}
    ft = re.search(r"Find articles with these terms[^`]*`([^`]+)`", cuerpo)
    ft = f" | Find articles with these terms: {ft.group(1)}" if ft else ""
    subs = re.findall(r"^- \*\*PD\d-([a-z])\*\*[^`]*`([^`]+)`", cuerpo, re.M)
    if subs:
        return {f"-{s.upper()}": f"Title, abstract or author-specified keywords: {q}{ft}" for s, q in subs}
    tak = re.search(r"Title, abstract or author-specified keywords[^`]*`([^`]+)`", cuerpo)
    return {"": f"Title, abstract or author-specified keywords: {tak.group(1)}{ft}"} if tak else {}


def contar(f: Path) -> int:
    return len(re.findall(r"^\s*@\w+\s*\{", f.read_text(encoding="utf-8-sig"), re.M))


def fecha(f: Path) -> str:
    return datetime.fromtimestamp(f.stat().st_mtime).strftime("%Y-%m-%d")


def main():
    with PLANTILLA.open(encoding="utf-8-sig", newline="") as fh:
        cols = next(csv.reader(fh))
    bloques = bloques_protocolo()
    filas = []
    for px in PREGUNTAS:
        for _, carpeta, nombre in BASES:
            cuerpo = bloques.get((px, carpeta), "")
            qs = queries(cuerpo, carpeta)
            if not qs:
                print(f"AVISO: sin query en el protocolo para {px} × {nombre}")
                qs = {"": ""}
            for suf, q in qs.items():
                if suf:  # sub-búsqueda con archivo propio
                    archivos = [BIB / carpeta / f"{px}{suf}.bib"]
                else:    # búsqueda única, posiblemente exportada en partes
                    archivos = sorted((BIB / carpeta).glob(f"{px}.bib")) + sorted((BIB / carpeta).glob(f"{px}-[A-Z].bib"))
                existentes = [a for a in archivos if a.exists()]
                hermanos = sorted((BIB / carpeta).glob(f"{px}*.bib"))
                ref = existentes or hermanos
                filas.append({
                    "Fecha de búsqueda": fecha(ref[0]) if ref else "",
                    "Base de datos": nombre,
                    "Query de búsqueda": q,
                    "Filtro": filtro(cuerpo),
                    "Total de Resultados": sum(contar(a) for a in existentes),
                    "PX": f"{px}{suf}",
                })
    for n, f in enumerate(filas, 1):
        f["N°"] = n
    with SALIDA.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(filas)
    print(f"{SALIDA.relative_to(ROOT)}: {len(filas)} búsquedas")
    for f in filas:
        print(f"  {f['N°']:>2} {f['PX']:6} {f['Base de datos']:15} {f['Total de Resultados']:>4}  {f['Fecha de búsqueda']}  filtro: {f['Filtro'][:70]}")


if __name__ == "__main__":
    main()
