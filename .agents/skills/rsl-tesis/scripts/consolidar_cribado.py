"""Valida y consolida los lotes cribados en cribado/lotes_salida/ hacia cribado_titulo.csv."""

from __future__ import annotations

import csv
from collections import Counter

from export_utils import resolve_workspace_root

VALID_LABELS = {"INCLUIR", "EXCLUIR", "DUDA"}


def main() -> None:
    root = resolve_workspace_root()
    dedup_csv = root / "cribado" / "deduplicados.csv"
    batch_out_dir = root / "cribado" / "lotes_salida"
    final_csv = root / "cribado" / "cribado_titulo.csv"
    dudas_csv = root / "cribado" / "dudas_titulo.csv"

    with dedup_csv.open("r", encoding="utf-8", newline="") as fh:
        dedup_reader = csv.DictReader(fh)
        dedup_headers = list(dedup_reader.fieldnames or [])
        dedup_rows = list(dedup_reader)

    decisions: dict[str, dict[str, str]] = {}
    batch_files = sorted(batch_out_dir.glob("lote_*_cribado.csv"))
    if not batch_files:
        raise FileNotFoundError(f"No se encontraron archivos lote_*_cribado.csv en {batch_out_dir}")

    for path in batch_files:
        with path.open("r", encoding="utf-8-sig", newline="") as fh:
            for row in csv.DictReader(fh):
                rec_id = (row.get("ID") or "").strip()
                label = (row.get("Clasificacion") or "").strip().upper()
                justif = (row.get("Justificacion") or "").strip()
                subtema = (row.get("Subtema_PX") or "").strip()

                if not rec_id:
                    raise ValueError(f"Fila sin ID en {path.name}")
                if rec_id in decisions:
                    raise ValueError(f"ID duplicado {rec_id} en {path.name}")
                if label not in VALID_LABELS:
                    raise ValueError(f"Clasificacion inválida '{label}' para ID={rec_id} en {path.name}")
                if not justif or not subtema:
                    raise ValueError(f"Justificacion o Subtema_PX vacío para ID={rec_id} en {path.name}")

                decisions[rec_id] = {
                    "Titulo_Original": (row.get("Titulo_Original") or "").strip(),
                    "Clasificacion_Titulo": label,
                    "Justificacion_Titulo": justif,
                    "Subtema_Sugerido": subtema,
                }

    expected_ids = {row["ID"].strip() for row in dedup_rows}
    missing_ids = sorted(expected_ids - set(decisions.keys()), key=int)
    extra_ids = sorted(set(decisions.keys()) - expected_ids, key=int)
    if missing_ids or extra_ids:
        raise ValueError(f"Discrepancia de IDs. Faltantes={missing_ids[:10]}, Sobrantes={extra_ids[:10]}")

    out_headers = dedup_headers[:1] + [
        "Clasificacion_Titulo",
        "Justificacion_Titulo",
        "Subtema_Sugerido",
    ] + dedup_headers[1:]

    counts: Counter[str] = Counter()
    by_db_label: dict[str, Counter[str]] = {lbl: Counter() for lbl in VALID_LABELS}
    dudas_rows: list[list[str]] = []

    with final_csv.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(out_headers)
        for row in dedup_rows:
            rec_id = row["ID"].strip()
            dec = decisions[rec_id]
            if dec["Titulo_Original"] and dec["Titulo_Original"] != row["Titulo_Original"].strip():
                raise ValueError(
                    f"Título alterado en ID={rec_id}: '{dec['Titulo_Original']}' != '{row['Titulo_Original']}'"
                )
            label = dec["Clasificacion_Titulo"]
            counts[label] += 1
            by_db_label[label][row["Fuente_maestra"]] += 1
            if label == "DUDA":
                dudas_rows.append(
                    [
                        rec_id,
                        row["PX_encontrados"],
                        row["BDs_encontradas"],
                        row["Año"],
                        row["Acceso_Abierto_BD"],
                        row["Titulo_Original"],
                        dec["Justificacion_Titulo"],
                        dec["Subtema_Sugerido"],
                    ]
                )
            out_row = (
                [row["ID"]]
                + [label, dec["Justificacion_Titulo"], dec["Subtema_Sugerido"]]
                + [row[col] for col in dedup_headers[1:]]
            )
            writer.writerow(out_row)

    with dudas_csv.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(
            [
                "ID",
                "PX_encontrados",
                "BDs_encontradas",
                "Año",
                "Acceso_Abierto_BD",
                "Titulo_Original",
                "Justificacion_Titulo",
                "Subtema_Sugerido",
            ]
        )
        writer.writerows(dudas_rows)

    print(f"Lotes consolidados: {len(batch_files)}")
    print(f"Total registros validados: {len(dedup_rows)}")
    for lbl in ("INCLUIR", "EXCLUIR", "DUDA"):
        bd_str = ", ".join(f"{k}={v}" for k, v in sorted(by_db_label[lbl].items()))
        print(f"  {lbl:7s}: {counts[lbl]:3d} ({bd_str})")
    print(f"\nArchivo consolidado: {final_csv}")
    print(f"Archivo de dudas:    {dudas_csv} ({len(dudas_rows)} filas)")


if __name__ == "__main__":
    main()
