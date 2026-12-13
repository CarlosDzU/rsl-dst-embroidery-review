#!/usr/bin/env python3
"""Completa 'Acceso Abierto (Si - No)' y 'Enlace Original (pdf)' en Plantilla-BD.csv vía OpenAlex."""
import csv
import json
import re
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BD_PATH = ROOT / "Plantilla-BD.csv"


def norm_doi(u: str) -> str:
    m = re.search(r"(10\.\d{4,9}/[-._;()/:A-Za-z0-9]+)", u or "")
    return m.group(1).rstrip(".") if m else ""


def query_openalex(doi: str, title: str):
    headers = {"User-Agent": "mailto:rsl-research@example.com"}
    urls = []
    if doi:
        urls.append(f"https://api.openalex.org/works/https://doi.org/{urllib.parse.quote(doi)}")
    if title:
        urls.append(f"https://api.openalex.org/works?per-page=1&filter=title.search:{urllib.parse.quote(title[:180])}")

    for u in urls:
        try:
            data = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=headers), timeout=15))
            w = data["results"][0] if "results" in data and data["results"] else (data if "id" in data else None)
            if not w:
                continue
            oa = w.get("open_access") or {}
            is_oa = oa.get("is_oa")
            best = w.get("best_oa_location") or {}
            pdf_url = best.get("pdf_url") or oa.get("oa_url") or ""
            if not pdf_url:
                for loc in w.get("locations") or []:
                    if loc.get("pdf_url"):
                        pdf_url = loc["pdf_url"]
                        break
            return is_oa, pdf_url
        except Exception:
            continue
    return None, ""


def main():
    with BD_PATH.open(encoding="utf-8-sig", newline="") as fh:
        r = csv.DictReader(fh)
        cols = r.fieldnames
        rows = list(r)

    targets = [
        i for i, row in enumerate(rows)
        if row["Pdf Accesible (Si - No)"].strip().lower() == "si"
        and (not row["Acceso Abierto (Si - No)"].strip() or not row["Enlace Original (pdf)"].strip())
    ]
    print(f"Registros objetivo (Pdf Accesible = Si): {len(targets)}")

    def process(idx: int):
        row = rows[idx]
        doi = norm_doi(row["URL (doi)"])
        is_oa, pdf_url = query_openalex(doi, row["Título original"])
        return idx, is_oa, pdf_url

    oa_upd = 0
    pdf_upd = 0
    with ThreadPoolExecutor(max_workers=8) as ex:
        for fut in as_completed([ex.submit(process, i) for i in targets]):
            idx, is_oa, pdf_url = fut.result()
            if not rows[idx]["Acceso Abierto (Si - No)"].strip() and is_oa is not None:
                rows[idx]["Acceso Abierto (Si - No)"] = "Si" if is_oa else "No"
                oa_upd += 1
            if not rows[idx]["Enlace Original (pdf)"].strip() and pdf_url:
                rows[idx]["Enlace Original (pdf)"] = pdf_url
                pdf_upd += 1

    # Para los de IEEE CSDL que aún queden vacíos en Acceso Abierto, marcar 'No' (descargados por suscripción)
    for idx in targets:
        if not rows[idx]["Acceso Abierto (Si - No)"].strip():
            rows[idx]["Acceso Abierto (Si - No)"] = "No"
            oa_upd += 1

    with BD_PATH.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)

    print(f"Acceso Abierto completado en {oa_upd} filas; Enlace Original (pdf) completado en {pdf_upd} filas.")


if __name__ == "__main__":
    main()
