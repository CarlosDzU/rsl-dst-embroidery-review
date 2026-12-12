"""Divide cribado/deduplicados.csv en lotes livianos de hasta 30 títulos para cribado."""

from __future__ import annotations

import argparse
import csv

from export_utils import resolve_workspace_root

BATCH_FIELDS = [
    "ID",
    "PX_encontrados",
    "BDs_encontradas",
    "Año",
    "Tipo_Documento",
    "Titulo_Original",
]


def main() -> None:
    parser = argparse.ArgumentParser(description="Divide deduplicados.csv en lotes de títulos.")
    parser.add_argument("--batch-size", type=int, default=30, help="Tamaño máximo de lote (por defecto 30).")
    args = parser.parse_args()

    root = resolve_workspace_root()
    input_csv = root / "cribado" / "deduplicados.csv"
    batch_in_dir = root / "cribado" / "lotes_entrada"
    batch_out_dir = root / "cribado" / "lotes_salida"

    batch_in_dir.mkdir(parents=True, exist_ok=True)
    batch_out_dir.mkdir(parents=True, exist_ok=True)

    for old_file in batch_in_dir.glob("lote_*.csv"):
        old_file.unlink()

    with input_csv.open("r", encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))

    total = len(rows)
    batch_size = max(1, args.batch_size)
    num_batches = (total + batch_size - 1) // batch_size

    for batch_idx in range(num_batches):
        chunk = rows[batch_idx * batch_size : (batch_idx + 1) * batch_size]
        out_path = batch_in_dir / f"lote_{batch_idx + 1:02d}.csv"
        with out_path.open("w", encoding="utf-8", newline="") as out_fh:
            writer = csv.writer(out_fh)
            writer.writerow(BATCH_FIELDS)
            for row in chunk:
                writer.writerow([row.get(col, "") for col in BATCH_FIELDS])

    print(f"Total registros leídos: {total}")
    print(f"Lotes generados (tamaño <= {batch_size}): {num_batches}")
    print(f"Entrada: {batch_in_dir}")
    print(f"Salida:  {batch_out_dir}")


if __name__ == "__main__":
    main()
