"""Inicializa la estructura base de un proyecto RSL (carpetas y plantillas CSV vacías)."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from export_utils import extract_protocol_questions, resolve_workspace_root

BUSQUEDA_HEADERS = [
    "N°",
    "Fecha de búsqueda",
    "Base de datos",
    "Query de búsqueda",
    "Filtro",
    "Total de Resultados",
    "PX",
]

BD_BASE_HEADERS = [
    "N°",
    "Año de la publicación",
    "URL (doi)",
    "BASE DE DATOS (SCOPUS-WOS-Etc)",
    "Título original",
    "Título Original traducido (Si corresponde - o sea corresponde si esta en otro idioma)",
    "Acceso Abierto (Si - No)",
    "Pdf Accesible (Si - No)",
    "Enlace Original (pdf)",
    "Resumen",
    "Resumen Traducido (Si corresponde)",
    "Análisis del resumen",
    "Incluido por Resumen (Si - No)",
    "Revista",
    "País de la Revista (scimago)",
    "URL Solo Revista",
    "Q(Scimago)",
    "Autores",
    "País donde se desarrollo la investigación",
    "Objetivos",
    "Tipo de investigación",
    "Participantes (Población o sujetos de investigación)",
    "Técnicas / Instrumentos",
    "Conclusiones",
    "Incluido para el análisis SI/NO)",
]


def has_data_rows(csv_path: Path) -> bool:
    """Comprueba si un CSV existente ya tiene filas de datos además del encabezado."""
    if not csv_path.exists():
        return False
    with csv_path.open("r", encoding="utf-8-sig", newline="") as fh:
        reader = csv.reader(fh)
        next(reader, None)
        return any(any(cell.strip() for cell in row) for row in reader)


def main() -> None:
    parser = argparse.ArgumentParser(description="Inicializa carpetas y plantillas CSV de RSL.")
    parser.add_argument(
        "--questions",
        nargs="+",
        default=None,
        help="Lista de preguntas (ej. P0 P1 P2 P3 P4 P5). Si se omite, se lee de protocolo-rsl.md.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Sobrescribe las plantillas CSV aunque ya existan.",
    )
    args = parser.parse_args()

    root = resolve_workspace_root()
    (root / "export").mkdir(exist_ok=True)
    (root / "cribado").mkdir(exist_ok=True)
    (root / "scripts").mkdir(exist_ok=True)

    if args.questions:
        px_cols = [q.upper() for q in args.questions]
    else:
        proto = root / "protocolo-rsl.md"
        if proto.exists():
            px_cols = sorted(extract_protocol_questions(proto).keys(), key=lambda x: int(x[1:]))
        else:
            px_cols = ["P0", "P1", "P2", "P3", "P4", "P5"]

    busqueda_csv = root / "Plantilla-Busqueda.csv"
    if args.force or not has_data_rows(busqueda_csv):
        with busqueda_csv.open("w", encoding="utf-8", newline="") as fh:
            csv.writer(fh).writerow(BUSQUEDA_HEADERS)
        print(f"Creado: {busqueda_csv}")
    else:
        print(f"Conservado (ya tiene datos): {busqueda_csv}")

    bd_csv = root / "Plantilla-BD.csv"
    if args.force or not has_data_rows(bd_csv):
        with bd_csv.open("w", encoding="utf-8", newline="") as fh:
            csv.writer(fh).writerow(BD_BASE_HEADERS + px_cols)
        print(f"Creado: {bd_csv} (con columnas {px_cols})")
    else:
        print(f"Conservado (ya tiene datos): {bd_csv}")


if __name__ == "__main__":
    main()
