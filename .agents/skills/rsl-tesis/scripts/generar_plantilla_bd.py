"""Consolida la evaluación de dudas por resumen y puebla Plantilla-BD.csv."""

from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path

from export_utils import resolve_workspace_root

VALID_DECISIONS = {"INCLUIR", "EXCLUIR"}
PX_RE = re.compile(r"\bP\d+\b")


def load_resolved_dudas(dudas_out_dir: Path, expected_dudas: dict[str, dict[str, str]]) -> dict[str, dict[str, str]]:
    """Carga y valida los lotes de evaluación de dudas por resumen."""
    if not expected_dudas:
        return {}

    files = sorted(dudas_out_dir.glob("dudas_*_resumen.csv"))
    if not files:
        raise FileNotFoundError(f"No se encontraron salidas dudas_*_resumen.csv en {dudas_out_dir}")

    resolved: dict[str, dict[str, str]] = {}
    for path in files:
        with path.open("r", encoding="utf-8-sig", newline="") as fh:
            for row in csv.DictReader(fh):
                rec_id = (row.get("ID") or "").strip()
                decision = (row.get("Clasificacion_Resumen") or "").strip().upper()
                analisis = (row.get("Analisis_Resumen") or "").strip()
                subtema = (row.get("Subtema_PX") or "").strip()
                titulo = (row.get("Titulo_Original") or "").strip()

                if not rec_id:
                    raise ValueError(f"Fila sin ID en {path.name}")
                if rec_id in resolved:
                    raise ValueError(f"ID duplicado {rec_id} en {path.name}")
                if rec_id not in expected_dudas:
                    raise ValueError(f"ID {rec_id} no corresponde a una DUDA original")
                if decision not in VALID_DECISIONS:
                    raise ValueError(f"Decisión inválida '{decision}' para ID={rec_id} en {path.name}")
                if not analisis or not subtema:
                    raise ValueError(f"Analisis_Resumen o Subtema_PX vacío para ID={rec_id} en {path.name}")
                if titulo and titulo != expected_dudas[rec_id]["Titulo_Original"].strip():
                    raise ValueError(
                        f"Título alterado en ID={rec_id}: '{titulo}' != '{expected_dudas[rec_id]['Titulo_Original']}'"
                    )

                resolved[rec_id] = {
                    "Clasificacion_Resumen": decision,
                    "Analisis_Resumen": analisis,
                    "Subtema_PX": subtema,
                }

    missing = sorted(set(expected_dudas.keys()) - set(resolved.keys()), key=int)
    if missing:
        raise ValueError(f"Faltan IDs de DUDA por evaluar: {missing[:10]}")
    return resolved


def infer_open_access(row: dict[str, str]) -> str:
    """Devuelve 'Si' si consta Open Access en metadatos; vacío si requiere verificación."""
    return "Si" if (row.get("Acceso_Abierto_BD") or "").strip() else ""


def extract_px_set(text: str) -> set[str]:
    """Extrae etiquetas P0..Pn desde una cadena como 'P1; P5'."""
    return set(PX_RE.findall((text or "").upper()))


def main() -> None:
    root = resolve_workspace_root()
    cribado_csv = root / "cribado" / "cribado_titulo.csv"
    dudas_out_dir = root / "cribado" / "dudas_salida"
    dudas_resueltas_csv = root / "cribado" / "dudas_resueltas.csv"
    plantilla_bd_csv = root / "Plantilla-BD.csv"

    with plantilla_bd_csv.open("r", encoding="utf-8-sig", newline="") as fh:
        bd_headers = next(csv.reader(fh))

    with cribado_csv.open("r", encoding="utf-8", newline="") as fh:
        all_rows = list(csv.DictReader(fh))

    expected_dudas = {
        row["ID"].strip(): row
        for row in all_rows
        if (row.get("Clasificacion_Titulo") or "").strip() == "DUDA"
    }
    resolved_dudas = load_resolved_dudas(dudas_out_dir, expected_dudas)

    dudas_counts: Counter[str] = Counter()
    with dudas_resueltas_csv.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(
            [
                "ID",
                "PX_encontrados",
                "BDs_encontradas",
                "Año",
                "Titulo_Original",
                "Clasificacion_Resumen",
                "Analisis_Resumen",
                "Subtema_PX",
            ]
        )
        for row in all_rows:
            rec_id = row["ID"].strip()
            if rec_id not in resolved_dudas:
                continue
            res = resolved_dudas[rec_id]
            dudas_counts[res["Clasificacion_Resumen"]] += 1
            writer.writerow(
                [
                    rec_id,
                    row["PX_encontrados"],
                    row["BDs_encontradas"],
                    row["Año"],
                    row["Titulo_Original"],
                    res["Clasificacion_Resumen"],
                    res["Analisis_Resumen"],
                    res["Subtema_PX"],
                ]
            )

    selected_rows: list[tuple[dict[str, str], str, str, set[str]]] = []
    title_in_count = 0
    abstract_in_count = 0

    for row in all_rows:
        rec_id = row["ID"].strip()
        cls_title = (row.get("Clasificacion_Titulo") or "").strip()
        if cls_title == "INCLUIR":
            title_in_count += 1
            px_tags = extract_px_set(row.get("Subtema_Sugerido", "")) or extract_px_set(
                row.get("PX_encontrados", "")
            )
            selected_rows.append((row, "No", "", px_tags))
        elif cls_title == "DUDA":
            res = resolved_dudas[rec_id]
            if res["Clasificacion_Resumen"] == "INCLUIR":
                abstract_in_count += 1
                px_tags = extract_px_set(res["Subtema_PX"]) or extract_px_set(
                    row.get("PX_encontrados", "")
                )
                selected_rows.append((row, "Si", res["Analisis_Resumen"], px_tags))

    selected_rows.sort(
        key=lambda item: (
            item[0].get("PX_encontrados", ""),
            item[0].get("Año", ""),
            item[0].get("Titulo_Original", "").lower(),
        )
    )

    px_cols = [col for col in bd_headers[25:] if PX_RE.fullmatch(col.strip().upper())]
    px_counts: Counter[str] = Counter()
    by_db: Counter[str] = Counter()

    with plantilla_bd_csv.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(bd_headers)
        for idx, (row, included_by_abstract, abstract_analysis, px_tags) in enumerate(selected_rows, 1):
            by_db[row["Fuente_maestra"]] += 1
            url_doi = (row.get("URL_DOI") or "").strip() or (row.get("URL_Original") or "").strip()
            px_values = []
            for px_col in px_cols:
                key = px_col.strip().upper()
                val = "Si" if key in px_tags else "No"
                if val == "Si":
                    px_counts[key] += 1
                px_values.append(val)

            writer.writerow(
                [
                    idx,
                    row.get("Año", ""),
                    url_doi,
                    row.get("BDs_encontradas", ""),
                    row.get("Titulo_Original", ""),
                    "",
                    infer_open_access(row),
                    "",
                    "",
                    row.get("Resumen", ""),
                    "",
                    abstract_analysis,
                    included_by_abstract,
                    row.get("Revista_o_Conferencia", ""),
                    "",
                    "",
                    "",
                    row.get("Autores", ""),
                    "",
                    "",
                    "",
                    "",
                    "",
                    "",
                    "",
                ]
                + px_values
            )

    print(f"Dudas evaluadas por resumen: {len(resolved_dudas)}")
    if resolved_dudas:
        print(f"  INCLUIR (por resumen): {dudas_counts['INCLUIR']}")
        print(f"  EXCLUIR (por resumen): {dudas_counts['EXCLUIR']}")
    print(f"\nTotal en {plantilla_bd_csv}: {len(selected_rows)} (columnas={len(bd_headers)})")
    print(f"  Pasaron por título (Incluido por Resumen = No):  {title_in_count}")
    print(f"  Pasaron por resumen (Incluido por Resumen = Si): {abstract_in_count}")
    print("  Por fuente maestra:", dict(sorted(by_db.items())))
    if px_cols:
        print("  Cobertura por subtema (Si):", {k: px_counts[k] for k in sorted(px_cols, key=lambda x: int(x.strip()[1:]))})


if __name__ == "__main__":
    main()
