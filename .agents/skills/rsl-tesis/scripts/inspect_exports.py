"""Inspecciona esquemas, conteos y archivos idénticos en export/ sin volcar textos completos."""

from __future__ import annotations

from collections import Counter
from pathlib import Path

from export_utils import (
    file_sha256,
    load_bib_records,
    load_csv_records,
    resolve_workspace_root,
)


def main() -> None:
    export_dir = resolve_workspace_root() / "export"
    files = sorted(p for p in export_dir.iterdir() if p.suffix in {".csv", ".bib"})
    hashes: dict[str, list[str]] = {}
    csv_schemas: dict[tuple[str, ...], list[str]] = {}
    bib_schemas: dict[tuple[str, ...], list[str]] = {}
    total = 0

    print(f"Archivos encontrados en {export_dir}: {len(files)}\n")
    for path in files:
        sha = file_sha256(path)
        hashes.setdefault(sha, []).append(path.name)

        if path.suffix == ".csv":
            header, rows = load_csv_records(path)
            total += len(rows)
            csv_schemas.setdefault(tuple(header), []).append(path.name)
            print(f"{path.name:28s} | count={len(rows):4d} | sha={sha}")
        elif path.suffix == ".bib":
            entries = load_bib_records(path)
            total += len(entries)
            types = dict(Counter(e["_entry_type"] for e in entries))
            fields = tuple(sorted({k for e in entries for k in e if not k.startswith("_")}))
            bib_schemas.setdefault(fields, []).append(path.name)
            print(f"{path.name:28s} | count={len(entries):4d} | types={types} | sha={sha}")

    print("\n--- Esquemas CSV ---")
    for cols, names in csv_schemas.items():
        print(f"Archivos ({len(names)}): {names}")
        print(f"Columnas ({len(cols)}): {list(cols)}\n")

    print("--- Esquemas BibTeX ---")
    for fields, names in bib_schemas.items():
        print(f"Archivos ({len(names)}): {names}")
        print(f"Campos ({len(fields)}): {list(fields)}\n")

    print(f"Total acumulado: {total}")
    dups = {h: names for h, names in hashes.items() if len(names) > 1}
    if dups:
        print("\nALERTA archivos byte-a-byte idénticos:")
        for h, names in dups.items():
            print(f"  SHA {h}: {names}")


if __name__ == "__main__":
    main()
