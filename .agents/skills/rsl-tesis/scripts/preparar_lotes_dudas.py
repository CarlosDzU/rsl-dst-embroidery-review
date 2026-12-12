"""Extrae las filas DUDA de cribado_titulo.csv en lotes de ~25-30 registros con su resumen."""

from __future__ import annotations

import argparse
import csv

from export_utils import resolve_workspace_root

FIELDS = [
    "ID",
    "PX_encontrados",
    "BDs_encontradas",
    "Año",
    "Titulo_Original",
    "Justificacion_Titulo",
    "Resumen",
]


def main() -> None:
    parser = argparse.ArgumentParser(description="Divide las filas DUDA con resumen en lotes pequeños.")
    parser.add_argument("--batch-size", type=int, default=26, help="Tamaño máximo por lote (por defecto 26).")
    args = parser.parse_args()

    root = resolve_workspace_root()
    input_csv = root / "cribado" / "cribado_titulo.csv"
    dudas_in_dir = root / "cribado" / "dudas_entrada"
    dudas_out_dir = root / "cribado" / "dudas_salida"

    dudas_in_dir.mkdir(parents=True, exist_ok=True)
    dudas_out_dir.mkdir(parents=True, exist_ok=True)

    for old_file in dudas_in_dir.glob("dudas_*.csv"):
        old_file.unlink()

    with input_csv.open("r", encoding="utf-8", newline="") as fh:
        dudas = [
            row
            for row in csv.DictReader(fh)
            if (row.get("Clasificacion_Titulo") or "").strip() == "DUDA"
        ]

    total = len(dudas)
    if total == 0:
        print("No existen registros DUDA en cribado_titulo.csv.")
        return

    batch_size = max(1, args.batch_size)
    num_batches = (total + batch_size - 1) // batch_size

    for idx in range(num_batches):
        chunk = dudas[idx * batch_size : (idx + 1) * batch_size]
        out_path = dudas_in_dir / f"dudas_{idx + 1:02d}.csv"
        with out_path.open("w", encoding="utf-8", newline="") as out_fh:
            writer = csv.writer(out_fh)
            writer.writerow(FIELDS)
            for row in chunk:
                writer.writerow([row.get(col, "") for col in FIELDS])
        print(f"{out_path.name}: {len(chunk)} filas")

    print(f"Total DUDA exportadas: {total} (en {num_batches} lotes)")


if __name__ == "__main__":
    main()
