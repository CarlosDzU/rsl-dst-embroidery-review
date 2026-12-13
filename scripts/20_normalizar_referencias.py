#!/usr/bin/env python3
"""Normaliza manuscrito/references.bib para la lista de referencias de Springer Nature.

Se ejecuta DESPUÉS de 17_preparar_datos_manuscrito.py (que regenera references.bib) y es idempotente.

  · Conserva solo los campos bibliográficos que imprime el estilo (elimina "Cited by" y avisos de
    acceso abierto de Scopus en `note`, afiliaciones, palabras clave, ISSN, resúmenes, etc.).
  · Normaliza `doi` (sin prefijo https://doi.org/) y elimina `url` cuando hay DOI: los enlaces
    internos de Scopus/IEEE/ScienceDirect no son la versión de registro.
  · Para las 3 entradas sin DOI verificadas (Crossref, DataCite, OpenAlex y doi.org) pone la URL
    oficial de la versión publicada y corrige metadatos de Scopus mal formados.
  · En actas (@inproceedings) mueve `journal` a `booktitle`; sustituye el título chino entre corchetes
    que añade Scopus por "(in Chinese)".
  · Pasa las claves BibTeX a ASCII (Miśkiewicz2026 → Miskiewicz2026), como las cita manuscript.tex.
  · Protege con llaves siglas, nombres propios y palabras en CamelCase del título para que el
    estilo (que pasa los títulos a minúsculas) no los altere: CAD, LLM, G-code, Miao, CADmium…
"""
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BIB = ROOT / "manuscrito" / "references.bib"

CAMPOS = {
    "author", "title", "journal", "booktitle", "year", "volume", "number", "pages",
    "doi", "url", "publisher", "editor", "address", "series", "edition", "institution",
    "organization", "school", "howpublished", "chapter", "note",
}

# Entradas sin DOI (comprobado 2026-12-13 en Crossref, DataCite, OpenAlex, DBLP y doi.org):
#   CEUR-WS no asigna DOI; TMLR publica en OpenReview sin DOI (solo existe el DOI del preprint arXiv).
SIN_DOI = {
    "Zasornova202493": {"url": "https://ceur-ws.org/Vol-3736/paper8.pdf"},
    "Govindarajan2026": {
        "url": "https://openreview.net/forum?id=lExqWvQht8",
        "title": "CADmium: Fine-Tuning Code Language Models for Text-Driven Sequential CAD Design",
        "volume": None,
        "note": "\\url{https://openreview.net/forum?id=lExqWvQht8}",
    },
    "Ataei2026": {
        "url": "https://openreview.net/forum?id=QiKZ2TPGL0",
        "volume": None,
        "note": "\\url{https://openreview.net/forum?id=QiKZ2TPGL0}",
    },
}

# Ubicación de editoriales: el estilo imprime "???" si una entrada de actas tiene editorial pero no ciudad.
EDITORIALES = {
    "Association for Computing Machinery, Inc": ("Association for Computing Machinery", "New York, NY, USA"),
    "Association for Computing Machinery": ("Association for Computing Machinery", "New York, NY, USA"),
    "Institute of Physics Publishing": ("IOP Publishing", "Bristol, UK"),
    "CEUR-WS": ("CEUR-WS.org", "Aachen, Germany"),
}
DIRECCIONES = {  # direcciones postales en mayúsculas exportadas por WoS
    "1200 NEW YORK AVE, NW, WASHINGTON, DC 20005 USA": "Washington, DC, USA",
    "445 HOES LANE, PISCATAWAY, NJ 08855-4141 USA": "Piscataway, NJ, USA",
}


def editores_scopus(valor: str) -> str:
    """Scopus exporta 'Apellido I.J. and ...'; BibTeX necesita 'Apellido, I.J.'."""
    partes = []
    for nombre in re.split(r"\s+and\s+", valor):
        m = re.match(r"^(.+?)\s+((?:[A-Z]\.-?)+)$", nombre.strip())
        partes.append(f"{m.group(1)}, {m.group(2)}" if m and "," not in nombre else nombre.strip())
    return " and ".join(partes)


# Títulos que Scopus exporta en MAYÚSCULAS: se pasan a sentence case conservando las siglas.
TITULOS = {
    "Wdowik202527": "Selected issues regarding AI-assisted design of superhard grinding pins and grinding wheels CAD models",
}

NOMBRES_PROPIOS = {
    "Changzhou", "Chinese", "Gorontalo", "Han", "Karawo", "Langer", "Miao", "Raynaud's",
    "Yangzhou", "Yao", "Tajima", "Wilcom", "Bernina", "Brother", "Janome", "Python",
    "Grasshopper", "Rhino", "Blender", "Industry",
}


def proteger_titulo(titulo: str) -> str:
    """Protege palabra a palabra; las que ya tienen llaves o comandos LaTeX no se tocan (idempotente)."""
    def proteger(w: str) -> str:
        if not w or "{" in w or "}" in w or "\\" in w:
            return w
        base = w.rstrip(".,:;")
        nucleo = re.sub(r"[’'](s)?$", "", base)
        partes = [p for p in re.split(r"[-/:]", nucleo) if p]
        # Sigla o CamelCase en alguna parte (CAD, LLMs, CADmium, 3D, PSS-modified) o letra suelta
        # en mayúscula seguida de guion (G-code, X-ray); "Fine-Tuning" o "Real-Time" no se protegen.
        sigla = any(any(c.isupper() for c in p[1:]) for p in partes)
        letra_guion = re.match(r"^[A-Z]-", nucleo) is not None
        propio = base in NOMBRES_PROPIOS or nucleo in NOMBRES_PROPIOS
        if base and (sigla or letra_guion or propio):
            return "{" + base + "}" + w[len(base):]
        return w

    return "".join(proteger(t) for t in re.split(r"(\s+)", titulo))


def leer_valor(texto: str, i: int):
    """Lee un valor {...} o "..." desde i (que apunta a { o ")."""
    if texto[i] == "{":
        prof, j = 0, i
        while j < len(texto):
            if texto[j] == "{":
                prof += 1
            elif texto[j] == "}":
                prof -= 1
                if prof == 0:
                    return texto[i + 1:j], j + 1
            j += 1
        raise ValueError("Llaves sin cerrar")
    j = texto.index('"', i + 1)
    return texto[i + 1:j], j + 1


def parsear(texto: str):
    entradas = []
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", texto):
        tipo, clave, i = m.group(1).lower(), m.group(2), m.end()
        campos = {}
        while True:
            mm = re.compile(r"\s*(\w+)\s*=\s*").match(texto, i)
            if not mm:
                break
            j = mm.end()
            if texto[j] in '{"':
                valor, j = leer_valor(texto, j)
            else:
                mv = re.compile(r"[^,}\s]+").match(texto, j)
                valor, j = mv.group(0), mv.end()
            campos[mm.group(1).lower()] = valor
            mc = re.compile(r"\s*,?").match(texto, j)
            i = mc.end()
        entradas.append((tipo, clave, campos))
    return entradas


def main():
    entradas = parsear(BIB.read_text(encoding="utf-8"))
    salida, cambios_url = [], 0
    for tipo, clave, campos in entradas:
        doi = campos.get("doi", "").strip()
        doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi, flags=re.I)
        campos = {k: v.strip() for k, v in campos.items() if k in CAMPOS and v.strip()}
        campos.pop("note", None)  # "Cited by", avisos de acceso abierto y nombres de congreso de Scopus
        if doi:
            campos["doi"] = doi
            if "url" in campos:
                del campos["url"]
                cambios_url += 1
        for k, v in SIN_DOI.get(clave, {}).items():
            if v is None:
                campos.pop(k, None)
            else:
                campos[k] = v
        if "editor" in campos:
            campos["editor"] = editores_scopus(campos["editor"])
        if campos.get("publisher") in EDITORIALES:
            campos["publisher"], direccion = EDITORIALES[campos["publisher"]]
            campos.setdefault("address", direccion)
        if campos.get("address") in DIRECCIONES:
            campos["address"] = DIRECCIONES[campos["address"]]
        if clave in TITULOS:
            campos["title"] = TITULOS[clave]
        if not doi and clave not in SIN_DOI:
            raise SystemExit(f"Entrada sin DOI no verificada: {clave}")
        if "title" in campos:
            campos["title"] = proteger_titulo(campos["title"])
        clave = unicodedata.normalize("NFKD", clave).encode("ascii", "ignore").decode()
        if tipo == "conference":
            tipo = "inproceedings"
        if tipo == "inproceedings" and "journal" in campos and "booktitle" not in campos:
            campos["booktitle"] = campos.pop("journal")  # Scopus exporta el nombre de las actas en journal
        if "title" in campos:  # título original en chino que Scopus añade entre corchetes
            campos["title"] = re.sub(r";\s*\[[^\]]*[\u4e00-\u9fff][^\]]*\]\s*$", " (in Chinese)", campos["title"])
        orden = ["author", "title", "journal", "booktitle", "editor", "series", "volume", "number",
                 "pages", "year", "publisher", "address", "institution", "organization", "doi", "url", "note"]
        claves = sorted(campos, key=lambda k: orden.index(k) if k in orden else len(orden))
        cuerpo = ",\n".join(f"  {k} = {{{campos[k]}}}" for k in claves)
        salida.append(f"@{tipo}{{{clave},\n{cuerpo}\n}}\n")

    BIB.write_text("\n".join(salida), encoding="utf-8")
    sin_doi = sum(1 for _, c, _ in entradas if c in SIN_DOI)
    print(f"{len(entradas)} entradas normalizadas en {BIB.relative_to(ROOT)}: "
          f"{len(entradas) - sin_doi} con DOI, {sin_doi} sin DOI con URL oficial; {cambios_url} URL redundantes eliminadas.")


if __name__ == "__main__":
    main()
