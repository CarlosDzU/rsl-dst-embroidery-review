#!/usr/bin/env python3
"""Convierte los PDF de articulos_pdf/ (XXX__titulo.pdf) a Markdown en articulos_txt/XXX__titulo.md.

- Solo texto: sin imágenes (ni en base64 ni como archivos). Encabezados, listas y
  tablas se conservan como Markdown (pymupdf4llm, modo pymupdf_rag).
- Cabecera de trazabilidad en cada .md: número, N° de Plantilla-BD.csv y título
  (tomados de articulos_pdf/indice_pdfs.csv).
- Se recorta la sección final de referencias para ahorrar contexto en la extracción a
  texto completo (Paso 11 de la skill rsl-tesis). Con --con-referencias se conserva.
- No reconvierte los .md existentes, salvo con --forzar.
- Avisa de los PDF sin capa de texto (escaneados): este script no hace OCR.

Uso (pymupdf4llm se ejecuta con uv, sin instalar nada en el sistema):
  uv run --with pymupdf4llm python3 scripts/11_pdf_a_markdown.py [--forzar] [--con-referencias]
"""
import csv
import re
import sys
from pathlib import Path

import pymupdf
from pymupdf4llm.helpers.pymupdf_rag import to_markdown

ROOT = Path(__file__).resolve().parent.parent
PDFS = ROOT / "articulos_pdf"
SALIDA = ROOT / "articulos_txt"
INDICE = PDFS / "indice_pdfs.csv"
REPORTE = SALIDA / "conversion_reporte.csv"
MIN_CHARS_TEXTO = 1500  # por debajo, el PDF probablemente es escaneado o está vacío

# Encabezado de referencias: línea que es solo el título de la sección (con o sin #, **, numeración).
RE_REFERENCIAS = re.compile(
    r"^\s*(?:#{1,6}\s*)?(?:\*\*)?\s*(?:\d+\.?\s*)?(?:\*\*)?\s*(?:\*\*)?\s*(?:\d+\.\s*)?"
    r"(references(?: and notes)?|reference list|(?:bibliography|references)(?: (?:&|and) (?:references|bibliography))?"
    r"|literature cited|works cited|referencias|bibliograf[ií]a)"
    r"\s*(?:\*\*)?\s*:?\s*$",
    re.I | re.M,
)
RE_IMAGEN = re.compile(r"!\[[^\]]*\]\([^)]*\)")  # por seguridad, aunque se ignoran las imágenes


def recortar_referencias(md: str) -> tuple[str, bool]:
    """Corta desde el ÚLTIMO encabezado de referencias, si está en la segunda mitad del texto."""
    candidatos = [m for m in RE_REFERENCIAS.finditer(md) if m.start() > len(md) * 0.5]
    if not candidatos:
        return md, False
    return md[:candidatos[-1].start()].rstrip() + "\n\n*[Sección de referencias omitida]*\n", True


def limpiar(md: str) -> str:
    md = RE_IMAGEN.sub("", md)
    md = re.sub(r"[ \t]+\n", "\n", md)
    return re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"


def main():
    forzar = "--forzar" in sys.argv
    con_refs = "--con-referencias" in sys.argv
    SALIDA.mkdir(exist_ok=True)

    indice = {}
    if INDICE.exists():
        with INDICE.open(encoding="utf-8-sig", newline="") as fh:
            indice = {r["Nombre nuevo"]: r for r in csv.DictReader(fh)}

    previo = {}  # conservar en el reporte los datos de los .md que no se reconvierten
    if REPORTE.exists():
        with REPORTE.open(encoding="utf-8-sig", newline="") as fh:
            previo = {r["Archivo"]: r for r in csv.DictReader(fh)}
    reporte, saltados = [], 0
    pdfs = sorted(PDFS.glob("*.pdf"))
    for i, pdf in enumerate(pdfs, 1):
        destino = SALIDA / f"{pdf.stem}.md"
        if destino.exists() and not forzar:
            saltados += 1
            reporte.append(previo.get(pdf.name) or {"Archivo": pdf.name, "Estado": "ya existía", "Páginas": "",
                                                    "Caracteres": "", "Referencias recortadas": ""})
            continue
        try:
            with pymupdf.open(pdf) as doc:
                paginas = doc.page_count
                md = to_markdown(doc, ignore_images=True, write_images=False, embed_images=False,
                                 ignore_graphics=False, force_text=True, show_progress=False)
        except Exception as e:  # PDF dañado o protegido
            print(f"[{i}/{len(pdfs)}] ERROR {pdf.name}: {e}")
            reporte.append({"Archivo": pdf.name, "Estado": f"error: {e}", "Páginas": "", "Caracteres": "", "Referencias recortadas": ""})
            continue

        md = limpiar(md)
        recortado = False
        if not con_refs:
            md, recortado = recortar_referencias(md)

        meta = indice.get(pdf.name, {})
        cabecera = (
            f"<!-- Archivo: {pdf.name} | Número: {meta.get('Número', '')} | "
            f"N° Plantilla-BD: {meta.get('N° Plantilla-BD', '')} -->\n"
            f"# {meta.get('Título original', pdf.stem)}\n\n"
        )
        destino.write_text(cabecera + md, encoding="utf-8")

        estado = "OK" if len(md) >= MIN_CHARS_TEXTO else "POCO TEXTO (¿escaneado? requiere OCR)"
        reporte.append({"Archivo": pdf.name, "Estado": estado, "Páginas": paginas,
                        "Caracteres": len(md), "Referencias recortadas": "Sí" if recortado else "No"})
        print(f"[{i}/{len(pdfs)}] {estado:5} {len(md):>7} car.  refs {'recortadas' if recortado else 'no encontradas'}  {pdf.name[:70]}")

    with REPORTE.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["Archivo", "Estado", "Páginas", "Caracteres", "Referencias recortadas"])
        w.writeheader()
        w.writerows(reporte)

    nuevos = reporte  # incluye los datos conservados de los .md ya existentes
    print(f"\nPDF: {len(pdfs)} | correctos: {sum(r['Estado'] == 'OK' for r in nuevos)} | "
          f"poco texto: {sum(r['Estado'].startswith('POCO') for r in nuevos)} | "
          f"errores: {sum(r['Estado'].startswith('error') for r in nuevos)} | "
          f"saltados (ya existían): {saltados} | "
          f"referencias recortadas: {sum(r['Referencias recortadas'] == 'Sí' for r in nuevos)}")
    print(f"Reporte: {REPORTE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
