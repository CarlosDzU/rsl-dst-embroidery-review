#!/usr/bin/env python3
"""Concatena, por pregunta (PG, PD1-PD5), los resultados de todas las bases en bibtex/{PX}.bib.

- Lee bibtex/{scopus,wos,sciencedirect,ieee}/{PX}*.bib.
- IEEE CSDL: usa el .bib exportado. Si existe el CSV homónimo, verifica que ambos
  correspondan a la misma búsqueda (coincidencia de títulos) y avisa si no.
  Si falta el .bib, convierte el CSV a BibTeX (@article / @inproceedings).
- No deduplica: la deduplicación se hace después, en el cribado.
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BIB = ROOT / "bibtex"
PREGUNTAS = ["PG", "PD1", "PD2", "PD3", "PD4", "PD5"]
BASES_BIB = ["scopus", "wos", "sciencedirect", "ieee"]
UMBRAL_COINCIDENCIA = 0.8  # fracción mínima de títulos del CSV presentes en el .bib


def archivos(carpeta: Path, px: str, ext: str):
    """{PX}.ext y {PX}-A.ext, {PX}-B.ext... (sin confundir PD1 con PD10)."""
    pat = re.compile(rf"^{px}(-[A-Z])?\.{ext}$")
    return sorted(f for f in carpeta.glob(f"*.{ext}") if pat.match(f.name))


def limpiar(v: str) -> str:
    v = (v or "").strip()
    if v.lower() == "null" or re.fullmatch(r"(null,\s*)*null", v):
        return ""
    v = v.replace("{", "").replace("}", "")
    v = re.sub(r"(?<!\\)&", r"\\&", v)
    return re.sub(r"\s+", " ", v)


def csv_a_bib(f: Path, px: str) -> tuple[str, int]:
    entradas = []
    with f.open(encoding="utf-8-sig", newline="") as fh:
        for i, r in enumerate(csv.DictReader(fh), 1):
            cat = (r.get("Category") or "").lower()
            tipo = "inproceedings" if "conference" in cat else "article"
            campo_pub = "booktitle" if tipo == "inproceedings" else "journal"
            autores = " and ".join(a.strip() for a in (r.get("Authors") or "").split(",") if a.strip() and a.strip().lower() != "null")
            campos = {
                "title": limpiar(r.get("Title")),
                "author": limpiar(autores),
                campo_pub: limpiar(r.get("Publication")),
                "abstract": limpiar(r.get("Abstract")),
                "doi": limpiar(r.get("DOI")),
                "affiliation": limpiar(r.get("Affiliations")),
                "note": limpiar(r.get("Category")),
                "source": "IEEE Computer Society Digital Library (CSDL)",
            }
            cuerpo = ",\n".join(f"  {k} = {{{v}}}" for k, v in campos.items() if v)
            entradas.append(f"@{tipo}{{ieee_{f.stem.replace('-', '_')}_{i:03d},\n{cuerpo}\n}}\n")
    return "\n".join(entradas), len(entradas)


def claves_vacias(txt: str, f: Path) -> str:
    """CSDL exporta algunas entradas sin clave ("@INPROCEEDINGS {,"): se genera
    {base}_{archivo}_{posición de la entrada en el archivo}."""
    pos = 0

    def repl(m):
        nonlocal pos
        pos += 1
        if m.group(2):  # la entrada ya tiene clave
            return m.group(0)
        return f"{m.group(1)}{{{f.parent.name}_{f.stem.replace('-', '_')}_{pos:03d}"

    return re.sub(r"^\s*(@\w+)\s*\{\s*([^,\s]*)(?=\s*,)", repl, txt, flags=re.M)


def norm_titulo(s: str) -> str:
    return re.sub(r"\W+", "", (s or "").lower())


def verificar_ieee(bib: Path):
    """Comprueba que ieee/X.bib y ieee/X.csv sean la misma exportación."""
    csv_f = bib.with_suffix(".csv")
    if not csv_f.exists():
        return
    tb = {norm_titulo(x) for x in re.findall(r"^\s*title\s*=\s*\{(.*)\},?\s*$", bib.read_text(encoding="utf-8-sig"), re.M | re.I)}
    with csv_f.open(encoding="utf-8-sig", newline="") as fh:
        tc = {norm_titulo(r.get("Title")) for r in csv.DictReader(fh)}
    frac = len(tb & tc) / len(tc) if tc else 1.0
    if frac < UMBRAL_COINCIDENCIA:
        print(f"  AVISO: ieee/{bib.name} solo coincide en {frac:.0%} con ieee/{csv_f.name}: ¿exportación equivocada?")


def main():
    for px in PREGUNTAS:
        partes, resumen = [], []
        for base in BASES_BIB:
            for f in archivos(BIB / base, px, "bib"):
                txt = f.read_text(encoding="utf-8-sig").strip()
                txt = claves_vacias(txt, f)
                n = len(re.findall(r"^\s*@\w+\s*\{", txt, re.M))
                partes.append(f"% ===== Fuente: {base}/{f.name} ({n} registros) =====\n\n{txt}\n")
                resumen.append((f"{base}/{f.name}", n))
        con_bib = {f.stem for f in archivos(BIB / "ieee", px, "bib")}
        for f in archivos(BIB / "ieee", px, "bib"):
            verificar_ieee(f)
        for f in (x for x in archivos(BIB / "ieee", px, "csv") if x.stem not in con_bib):
            txt, n = csv_a_bib(f, px)
            partes.append(f"% ===== Fuente: ieee/{f.name} ({n} registros, convertido de CSV) =====\n\n{txt}")
            resumen.append((f"ieee/{f.name}", n))
        # Claves con espacios -> '_'; claves repetidas (mismo artículo en dos bases)
        # -> sufijo _2, _3... para que ningún lector BibTeX descarte entradas.
        vistos: dict[str, int] = {}

        def renombrar(m):
            clave = re.sub(r"\s+", "_", m.group(2).strip())  # Scopus genera claves con espacios
            vistos[clave] = vistos.get(clave, 0) + 1
            nueva = clave if vistos[clave] == 1 else f"{clave}_{vistos[clave]}"
            return f"{m.group(1)}{{{nueva},"

        texto = re.sub(r"^\s*(@\w+)\s*\{\s*([^,\n]+?)\s*,", renombrar, "\n".join(partes), flags=re.M)
        salida = BIB / f"{px}.bib"
        salida.write_text(texto, encoding="utf-8")
        total = sum(n for _, n in resumen)
        print(f"{salida.relative_to(ROOT)}: {total} registros <- " + ", ".join(f"{a} ({n})" for a, n in resumen))


if __name__ == "__main__":
    main()
