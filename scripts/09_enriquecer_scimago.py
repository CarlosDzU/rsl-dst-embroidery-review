#!/usr/bin/env python3
"""Enriquece Plantilla-BD.csv con País, URL y Cuartil desde scimagojr 2025.csv.

- Excluye actas de congresos/conferencias (solo revistas).
- Cruza por título normalizado (decodificando entidades HTML y variantes bilingües '/')
  contra ~/Descargas/scimagojr 2025.csv.
- Rellena 'País de la Revista (scimago)', 'URL Solo Revista' y 'Q(Scimago)' en
  Plantilla-BD.csv.
- Exporta las revistas únicas sin match a cribado/revistas_sin_scimago.csv.
"""
import csv
import html
import re
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BD_PATH = ROOT / "Plantilla-BD.csv"
SCIMAGO_PATH = Path("~/Descargas/scimagojr 2025.csv").expanduser()
SIN_MATCH_PATH = ROOT / "cribado" / "revistas_sin_scimago.csv"

CONF_RE = re.compile(
    r"\b(proceedings|conference|conferences|symposium|workshop|workshops|"
    r"congress|congreso|colloquium|meeting|seminar|intl\s+conf|"
    r"icse|chi|uist|siggraph|acadia|isca|icra|iros|cvpr|iccv|eccv|"
    r"neurips|icml|iclr|aaai|ijcai|acl|emnlp|kdd|www|recsys|vis|ieee\s+vis|"
    r"lecture notes|ceur|procedia)\b",
    re.I,
)


def norm(s: str) -> str:
    s = html.unescape(s or "")
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def main():
    if not SCIMAGO_PATH.exists():
        raise FileNotFoundError(f"No se encontró {SCIMAGO_PATH}")

    by_title = {}
    with SCIMAGO_PATH.open(encoding="utf-8-sig", newline="") as fh:
        for s in csv.DictReader(fh, delimiter=";"):
            k = norm(s["Title"])
            if k and k not in by_title:
                by_title[k] = s

    with BD_PATH.open(encoding="utf-8-sig", newline="") as fh:
        r = csv.DictReader(fh)
        cols = r.fieldnames
        rows = list(r)

    revistas_unicas = set()
    confs_excluidas = 0
    matched_revistas = set()
    unmatched = {}
    actualizadas = 0

    for row in rows:
        rev = row["Revista"].strip()
        if not rev:
            continue
        if CONF_RE.search(rev):
            confs_excluidas += 1
            continue

        revistas_unicas.add(rev)
        # Intentar match exacto y variantes separadas por '/' o ':'
        candidatos = [norm(rev)]
        if "/" in rev:
            candidatos.extend(norm(p) for p in rev.split("/") if p.strip())

        hit = None
        for c in candidatos:
            if c in by_title:
                hit = by_title[c]
                break

        if hit:
            matched_revistas.add(rev)
            row["País de la Revista (scimago)"] = hit.get("Country", "").strip()
            sid = hit.get("Sourceid", "").strip()
            if sid:
                row["URL Solo Revista"] = f"https://www.scimagojr.com/journalsearch.php?q={sid}&tip=sid"
            row["Q(Scimago)"] = hit.get("SJR Best Quartile", "").strip()
            actualizadas += 1
        else:
            unmatched[rev] = unmatched.get(rev, 0) + 1

    with BD_PATH.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)

    with SIN_MATCH_PATH.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["Revista", "Registros en Plantilla-BD"])
        for rev in sorted(unmatched):
            w.writerow([rev, unmatched[rev]])

    print(f"Registros de conferencia excluidos: {confs_excluidas}")
    print(f"Revistas únicas (no conferencia): {len(revistas_unicas)}")
    print(f"Revistas únicas con match en Scimago 2025: {len(matched_revistas)} ({actualizadas} filas actualizadas)")
    print(f"Revistas únicas sin match: {len(unmatched)} (guardadas en {SIN_MATCH_PATH.relative_to(ROOT)})")
    print("Distribución de cuartiles en filas actualizadas:", Counter(r["Q(Scimago)"] for r in rows if r["Q(Scimago)"]))


if __name__ == "__main__":
    main()
