"""Cuenta los resultados exportados en export/ y llena Plantilla-Busqueda.csv."""

from __future__ import annotations

from collections import defaultdict
import csv
from datetime import datetime
from pathlib import Path

from export_utils import (
    extract_protocol_filters,
    extract_protocol_queries,
    file_sha256,
    load_bib_records,
    load_csv_records,
    parse_export_filename,
    resolve_workspace_root,
)

HEADER = [
    "N°",
    "Fecha de búsqueda",
    "Base de datos",
    "Query de búsqueda",
    "Filtro",
    "Total de Resultados",
    "PX",
]

LOW_COUNT_THRESHOLD = 5
HIGH_COUNT_THRESHOLD = 500


def count_export_file(path: Path) -> int:
    """Cuenta registros de un archivo CSV o BibTeX."""
    if path.suffix == ".csv":
        _, rows = load_csv_records(path)
        return len(rows)
    if path.suffix == ".bib":
        return len(load_bib_records(path))
    raise ValueError(f"Formato no soportado: {path}")


def main() -> None:
    root = resolve_workspace_root()
    export_dir = root / "export"
    protocol_path = root / "protocolo-rsl.md"
    output_csv = root / "Plantilla-Busqueda.csv"

    queries = extract_protocol_queries(protocol_path) if protocol_path.exists() else {}
    filters_map = extract_protocol_filters(protocol_path)

    parsed_files: list[tuple[int, str, str, Path]] = []
    for path in sorted(export_dir.iterdir()):
        if path.suffix not in {".csv", ".bib"}:
            continue
        parsed = parse_export_filename(path.name)
        if parsed is None:
            print(f"AVISO: archivo ignorado por nombre fuera de patrón px-bd.(csv|bib): {path.name}")
            continue
        px, db_name, _ = parsed
        parsed_files.append((int(px[1:]), db_name, px, path))

    parsed_files.sort(key=lambda item: (item[0], item[1], item[3].name))

    rows_out: list[list[str | int]] = []
    hashes: dict[str, list[str]] = {}
    totals_by_px: dict[str, int] = defaultdict(int)
    totals_by_db: dict[str, int] = defaultdict(int)
    low_results: list[tuple[str, str, int]] = []
    high_results: list[tuple[str, str, int]] = []

    for idx, (_, db_name, px, export_path) in enumerate(parsed_files, 1):
        query = queries.get((px, db_name), "")
        filtro = filters_map.get(db_name, "")
        count = count_export_file(export_path)
        sha = file_sha256(export_path)
        hashes.setdefault(sha, []).append(export_path.name)
        search_date = datetime.fromtimestamp(export_path.stat().st_mtime).strftime("%Y-%m-%d")

        rows_out.append([idx, search_date, db_name, query, filtro, count, px])
        totals_by_px[px] += count
        totals_by_db[db_name] += count
        if count <= LOW_COUNT_THRESHOLD:
            low_results.append((px, db_name, count))
        if count >= HIGH_COUNT_THRESHOLD:
            high_results.append((px, db_name, count))

    with output_csv.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(HEADER)
        writer.writerows(rows_out)

    total_bruto = sum(totals_by_px.values())
    print(f"Actualizado {output_csv} con {len(rows_out)} filas.\n")
    print("Resumen por pregunta:")
    for px in sorted(totals_by_px.keys(), key=lambda x: int(x[1:])):
        print(f"  {px}: {totals_by_px[px]}")
    print("\nResumen por base de datos:")
    for db_name in sorted(totals_by_db.keys()):
        print(f"  {db_name:16s}: {totals_by_db[db_name]}")
    print(f"\nTotal bruto: {total_bruto}")

    dups = {h: names for h, names in hashes.items() if len(names) > 1}
    if dups:
        print("\nALERTA - Archivos idénticos detectados:")
        for h, names in dups.items():
            print(f"  SHA {h}: {names}")
    if low_results:
        print(f"\nALERTA - Consultas con <= {LOW_COUNT_THRESHOLD} resultados (revisar ampliación):")
        for px, db_name, count in low_results:
            print(f"  {px} | {db_name}: {count}")
    if high_results:
        print(f"\nALERTA - Consultas con >= {HIGH_COUNT_THRESHOLD} resultados (revisar acotamiento):")
        for px, db_name, count in high_results:
            print(f"  {px} | {db_name}: {count}")


if __name__ == "__main__":
    main()
