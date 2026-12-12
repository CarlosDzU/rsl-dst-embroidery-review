"""Genera el libro Excel RSL.xlsx con casillas simples y la paleta de plantilla_RSL.xlsx."""

from __future__ import annotations

import csv
import re
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

from export_utils import extract_protocol_questions, resolve_workspace_root

INVALID_XML_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
PX_TAG_RE = re.compile(r"^P\d+$", re.IGNORECASE)

# Paleta por defecto de plantilla_RSL.xlsx (se revalida leyendo la plantilla si está disponible)
DEFAULT_PALETTE = {
    "gray": "FFE7E6E6",
    "blue": "FFD9E2F3",
    "green": "FFE2EFD9",
    "peach": "FFFBE4D5",
    "yellow": "FFFFE598",
}

FONT_HEADER_BLACK = Font(name="Arial", size=10, bold=True, color="FF000000")
FONT_HEADER_RED = Font(name="Arial", size=10, bold=True, color="FFFF0000")
FONT_BOLD = Font(name="Arial", size=10, bold=True, color="FF000000")
FONT_BODY = Font(name="Arial", size=10, color="FF000000")

BORDER_HEADER = Border(
    left=Side(style="thin", color="FF000000"),
    right=Side(style="thin", color="FF000000"),
    top=Side(style="thin", color="FF000000"),
    bottom=Side(style="thin", color="FF000000"),
)
BORDER_CELL = Border(
    left=Side(style="thin", color="FFD9D9D9"),
    right=Side(style="thin", color="FFD9D9D9"),
    top=Side(style="thin", color="FFD9D9D9"),
    bottom=Side(style="thin", color="FFD9D9D9"),
)


def find_template_xlsx(root: Path) -> Path | None:
    """Busca plantilla_RSL.xlsx en el proyecto o en resources/ de la skill."""
    candidates = [
        root / "plantilla_RSL.xlsx",
        Path(__file__).resolve().parent.parent / "resources" / "plantilla_RSL.xlsx",
    ]
    for cand in candidates:
        if cand.exists():
            return cand
    return None


def load_palette_fills(root: Path) -> dict[str, PatternFill]:
    """Carga los colores de plantilla_RSL.xlsx por posición de columna si existe."""
    colors = dict(DEFAULT_PALETTE)
    tpl = find_template_xlsx(root)
    if tpl is not None:
        wb = load_workbook(tpl, data_only=True)
        ws = wb[wb.sheetnames[0]]
        col_sample = {"gray": 1, "blue": 5, "green": 13, "peach": 14, "yellow": 20}
        for key, col_idx in col_sample.items():
            fill = ws.cell(row=1, column=col_idx).fill
            if fill and fill.fill_type == "solid" and fill.fgColor.type == "rgb" and fill.fgColor.rgb:
                colors[key] = fill.fgColor.rgb
        wb.close()
    return {
        k: PatternFill(start_color=rgb, end_color=rgb, fill_type="solid")
        for k, rgb in colors.items()
    }


def sanitize_cell(value: str, numeric: bool = False) -> str | int:
    """Limpia caracteres inválidos XML y opcionalmente convierte enteros."""
    text = INVALID_XML_RE.sub("", (value or "").strip())
    if numeric and text.isdigit():
        return int(text)
    if isinstance(text, str) and text.startswith("="):
        return "'" + text
    return text


def read_csv_rows(path: Path) -> tuple[list[str], list[list[str]]]:
    """Lee encabezados y filas de un CSV UTF-8."""
    with path.open("r", encoding="utf-8-sig", newline="") as fh:
        reader = csv.reader(fh)
        headers = next(reader)
        rows = list(reader)
    return headers, rows


def bd_header_style(col_idx: int, fills: dict[str, PatternFill]) -> tuple[PatternFill, Font]:
    """Asigna fill y font de plantilla_RSL.xlsx a cada columna de BD."""
    if 1 <= col_idx <= 4:
        return fills["gray"], FONT_HEADER_BLACK
    if 5 <= col_idx <= 12 or col_idx in {18, 19}:
        return fills["blue"], FONT_HEADER_BLACK
    if col_idx in {13, 25}:
        return fills["green"], FONT_HEADER_BLACK
    if 14 <= col_idx <= 17:
        return fills["peach"], FONT_HEADER_BLACK
    if 20 <= col_idx <= 24:
        return fills["yellow"], FONT_HEADER_BLACK
    return fills["gray"], FONT_HEADER_RED


def documentos_header_fill(col_name: str, fills: dict[str, PatternFill]) -> PatternFill:
    """Asigna a cada columna de Documentos el color equivalente de plantilla_RSL.xlsx."""
    gray_cols = {
        "ID",
        "PX_encontrados",
        "BDs_encontradas",
        "Año",
        "DOI",
        "URL_DOI",
        "Archivos_origen",
        "Total_apariciones",
        "Criterio_dedup",
        "Fuente_maestra",
    }
    green_cols = {
        "Clasificacion_Titulo",
        "Clasificacion_Resumen",
        "Decision_Final",
        "Justificacion_Titulo",
        "Subtema_Sugerido",
    }
    peach_cols = {
        "Revista_o_Conferencia",
        "Revista_ISO",
        "Editorial",
        "ISSN",
        "eISSN",
        "Volumen",
        "Numero",
        "Paginas",
        "Numero_Articulo",
        "Mes",
        "Early_Access_Date",
        "Areas_Investigacion",
        "Categorias_WoS",
        "Indice_WoS",
        "Veces_Citado_WoS",
        "Unique_ID_WoS",
        "Nota_SD",
    }
    if col_name in gray_cols:
        return fills["gray"]
    if col_name in green_cols:
        return fills["green"]
    if col_name in peach_cols:
        return fills["peach"]
    return fills["blue"]


def build_bd_sheet(
    wb: Workbook,
    root: Path,
    px_labels: dict[str, str],
    fills: dict[str, PatternFill],
) -> int:
    """Crea la hoja 'BD' sin filtros ni paneles congelados."""
    ws = wb.active
    ws.title = "BD"
    headers, rows = read_csv_rows(root / "Plantilla-BD.csv")
    display_headers = [px_labels.get(h.strip().upper(), h) for h in headers]

    numeric_cols = {0, 1}
    wrap_cols = {4, 9, 11, 13, 17}

    ws.append(display_headers)
    ws.row_dimensions[1].height = 165
    for c_idx in range(1, len(display_headers) + 1):
        cell = ws.cell(row=1, column=c_idx)
        fill, font = bd_header_style(c_idx, fills)
        cell.fill = fill
        cell.font = font
        cell.border = BORDER_HEADER
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

    for row in rows:
        cleaned = [sanitize_cell(val, numeric=(idx in numeric_cols)) for idx, val in enumerate(row)]
        ws.append(cleaned)
        r_idx = ws.max_row
        for c_idx in range(1, len(display_headers) + 1):
            cell = ws.cell(row=r_idx, column=c_idx)
            cell.font = FONT_BODY
            cell.border = BORDER_CELL
            cell.alignment = Alignment(
                vertical="top",
                horizontal="center" if (c_idx - 1 in numeric_cols or c_idx >= 26 or c_idx in {7, 13}) else "left",
                wrap_text=((c_idx - 1) in wrap_cols),
            )

    custom_widths = {
        1: 6, 2: 14, 3: 32, 4: 24, 5: 46, 6: 24, 7: 15, 8: 15, 9: 24,
        10: 55, 11: 24, 12: 42, 13: 17, 14: 34, 15: 18, 16: 22, 17: 13,
        18: 36, 19: 20, 20: 22, 21: 18, 22: 22, 23: 22, 24: 24, 25: 18,
    }
    for c_idx in range(1, len(display_headers) + 1):
        default_w = 44 if c_idx == 26 else (34 if c_idx > 26 else 18)
        ws.column_dimensions[get_column_letter(c_idx)].width = custom_widths.get(c_idx, default_w)

    return len(rows)


def build_busqueda_sheet(
    wb: Workbook,
    root: Path,
    px_labels: dict[str, str],
    fills: dict[str, PatternFill],
) -> None:
    """Crea la hoja 'Busqueda' con totales y detalle breve de duplicados."""
    ws = wb.create_sheet(title="Busqueda")
    headers, rows = read_csv_rows(root / "Plantilla-Busqueda.csv")

    ws.append(headers)
    ws.row_dimensions[1].height = 30
    for c_idx in range(1, len(headers) + 1):
        cell = ws.cell(row=1, column=c_idx)
        cell.fill = fills["green"]
        cell.font = FONT_HEADER_BLACK
        cell.border = BORDER_HEADER
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

    dbs_seen: list[str] = []
    pxs_seen: list[str] = []
    for row in rows:
        db_val = sanitize_cell(row[2])
        px_val = sanitize_cell(row[6])
        if isinstance(db_val, str) and db_val and db_val not in dbs_seen:
            dbs_seen.append(db_val)
        if isinstance(px_val, str) and px_val and px_val not in pxs_seen:
            pxs_seen.append(px_val)

        cleaned = [
            sanitize_cell(row[0], numeric=True),
            sanitize_cell(row[1]),
            db_val,
            sanitize_cell(row[3]),
            sanitize_cell(row[4]),
            sanitize_cell(row[5], numeric=True),
            px_val,
        ]
        ws.append(cleaned)
        r_idx = ws.max_row
        ws.row_dimensions[r_idx].height = 42
        for c_idx in range(1, len(headers) + 1):
            cell = ws.cell(row=r_idx, column=c_idx)
            cell.font = FONT_BODY
            cell.border = BORDER_CELL
            cell.alignment = Alignment(
                vertical="top",
                horizontal="center" if c_idx in {1, 2, 6, 7} else "left",
                wrap_text=(c_idx in {4, 5}),
            )

    last_data_row = len(rows) + 1
    total_row = last_data_row + 1
    ws.row_dimensions[total_row].height = 24
    ws.cell(row=total_row, column=1, value="TOTAL")
    ws.cell(row=total_row, column=5, value=f"Total de registros brutos obtenidos ({len(rows)} búsquedas):")
    ws.cell(row=total_row, column=6, value=f"=SUM(F2:F{last_data_row})")
    for c_idx in range(1, len(headers) + 1):
        cell = ws.cell(row=total_row, column=c_idx)
        cell.fill = fills["gray"]
        cell.font = FONT_BOLD
        cell.border = BORDER_CELL
        cell.alignment = Alignment(vertical="center", horizontal="center" if c_idx in {1, 6, 7} else "left")

    start_summary = total_row + 2
    ws.row_dimensions[start_summary].height = 24
    ws.cell(row=start_summary, column=1, value="Base de datos").fill = fills["green"]
    ws.cell(row=start_summary, column=2, value="Total Resultados").fill = fills["green"]
    for c in (1, 2):
        cell = ws.cell(row=start_summary, column=c)
        cell.font = FONT_HEADER_BLACK
        cell.border = BORDER_HEADER
        cell.alignment = Alignment(horizontal="center", vertical="center")

    for i, db in enumerate(sorted(dbs_seen), 1):
        r = start_summary + i
        ws.cell(row=r, column=1, value=db).border = BORDER_CELL
        ws.cell(row=r, column=1).font = FONT_BODY
        c_sum = ws.cell(row=r, column=2, value=f'=SUMIF($C$2:$C${last_data_row}, A{r}, $F$2:$F${last_data_row})')
        c_sum.border = BORDER_CELL
        c_sum.font = FONT_BODY
        c_sum.alignment = Alignment(horizontal="center", vertical="center")

    r_db_tot = start_summary + len(dbs_seen) + 1
    ws.cell(row=r_db_tot, column=1, value="Total").font = FONT_BOLD
    ws.cell(row=r_db_tot, column=1).fill = fills["gray"]
    ws.cell(row=r_db_tot, column=1).border = BORDER_CELL
    c_tot_db = ws.cell(row=r_db_tot, column=2, value=f"=SUM(B{start_summary + 1}:B{r_db_tot - 1})")
    c_tot_db.font = FONT_BOLD
    c_tot_db.fill = fills["gray"]
    c_tot_db.border = BORDER_CELL
    c_tot_db.alignment = Alignment(horizontal="center", vertical="center")

    ws.cell(row=start_summary, column=4, value="Pregunta").fill = fills["green"]
    ws.cell(row=start_summary, column=5, value="Total Resultados").fill = fills["green"]
    for c in (4, 5):
        cell = ws.cell(row=start_summary, column=c)
        cell.font = FONT_HEADER_BLACK
        cell.border = BORDER_HEADER
        cell.alignment = Alignment(horizontal="center", vertical="center")

    pxs_sorted = sorted(pxs_seen, key=lambda x: int(x[1:]) if PX_TAG_RE.match(x) else 999)
    for i, px in enumerate(pxs_sorted, 1):
        r = start_summary + i
        label = px_labels.get(px.upper(), px)
        ws.row_dimensions[r].height = 68 if len(label) > 220 else 42
        c_lbl = ws.cell(row=r, column=4, value=label)
        c_lbl.border = BORDER_CELL
        c_lbl.font = FONT_BODY
        c_lbl.alignment = Alignment(vertical="center", wrap_text=True)
        c_px = ws.cell(row=r, column=5, value=f'=SUMIF($G$2:$G${last_data_row}, LEFT(D{r}, {len(px)}), $F$2:$F${last_data_row})')
        c_px.border = BORDER_CELL
        c_px.font = FONT_BODY
        c_px.alignment = Alignment(horizontal="center", vertical="center")

    r_px_tot = start_summary + len(pxs_sorted) + 1
    ws.row_dimensions[r_px_tot].height = 24
    ws.cell(row=r_px_tot, column=4, value="Total").font = FONT_BOLD
    ws.cell(row=r_px_tot, column=4).fill = fills["gray"]
    ws.cell(row=r_px_tot, column=4).border = BORDER_CELL
    c_tot_px = ws.cell(row=r_px_tot, column=5, value=f"=SUM(E{start_summary + 1}:E{r_px_tot - 1})")
    c_tot_px.font = FONT_BOLD
    c_tot_px.fill = fills["gray"]
    c_tot_px.border = BORDER_CELL
    c_tot_px.alignment = Alignment(horizontal="center", vertical="center")

    _, audit_rows = read_csv_rows(root / "cribado" / "duplicados_auditoria.csv")
    _, cribado_rows = read_csv_rows(root / "cribado" / "cribado_titulo.csv")
    _, dudas_rows = read_csv_rows(root / "cribado" / "dudas_resueltas.csv")

    by_doi = sum(1 for r in audit_rows if r[0] == "DOI exacto")
    by_title = sum(1 for r in audit_rows if r[0] == "Titulo exacto")
    intra_bd = sum(1 for r in audit_rows if r[3] == r[7])
    inter_bd = sum(1 for r in audit_rows if r[3] != r[7])

    title_in = sum(1 for r in cribado_rows if r[1] == "INCLUIR")
    title_out = sum(1 for r in cribado_rows if r[1] == "EXCLUIR")
    title_doubt = sum(1 for r in cribado_rows if r[1] == "DUDA")
    abs_in = sum(1 for r in dudas_rows if r[5] == "INCLUIR")
    abs_out = sum(1 for r in dudas_rows if r[5] == "EXCLUIR")

    dup_start = max(r_db_tot, r_px_tot) + 2
    ws.row_dimensions[dup_start].height = 24
    ws.cell(row=dup_start, column=1, value="Detalle breve de duplicados y flujo").fill = fills["green"]
    ws.cell(row=dup_start, column=2, value="Cantidad").fill = fills["green"]
    ws.cell(row=dup_start, column=3, value="Observación").fill = fills["green"]
    for c in (1, 2, 3):
        cell = ws.cell(row=dup_start, column=c)
        cell.font = FONT_HEADER_BLACK
        cell.border = BORDER_HEADER
        cell.alignment = Alignment(horizontal="center", vertical="center")

    summary_items = [
        ("Registros brutos obtenidos", f"=F{total_row}", f"Suma de las {len(rows)} consultas"),
        ("Duplicados eliminados", len(audit_rows), f"{by_doi} por DOI exacto + {by_title} por título exacto ({intra_bd} intra-BD, {inter_bd} inter-BD)"),
        ("Registros únicos (hoja Documentos)", len(cribado_rows), "Base deduplicada para cribado inicial por título"),
        ("Cribado por título: INCLUIR", title_in, "Pasan directo a hoja BD (Incluido por Resumen = No)"),
        ("Cribado por título: EXCLUIR", title_out, "Descartados por título"),
        ("Cribado por título: DUDA -> Resumen", title_doubt, f"Evaluados por resumen: {abs_in} INCLUIR / {abs_out} EXCLUIR"),
        ("Total final en hoja BD", title_in + abs_in, f"{title_in} por título + {abs_in} por resumen"),
    ]
    for offset, (label, val, note) in enumerate(summary_items, 1):
        r = dup_start + offset
        ws.row_dimensions[r].height = 24
        c_lbl = ws.cell(row=r, column=1, value=label)
        c_lbl.border = BORDER_CELL
        c_lbl.font = FONT_BODY
        c_lbl.alignment = Alignment(vertical="center")
        c_val = ws.cell(row=r, column=2, value=val)
        c_val.border = BORDER_CELL
        c_val.font = FONT_BOLD
        c_val.alignment = Alignment(horizontal="center", vertical="center")
        c_note = ws.cell(row=r, column=3, value=note)
        c_note.border = BORDER_CELL
        c_note.font = FONT_BODY
        c_note.alignment = Alignment(vertical="center", wrap_text=True)

    widths = {1: 30, 2: 16, 3: 52, 4: 64, 5: 42, 6: 18, 7: 10}
    for col_idx, width in widths.items():
        ws.column_dimensions[get_column_letter(col_idx)].width = width


def build_documentos_sheet(wb: Workbook, root: Path, fills: dict[str, PatternFill]) -> int:
    """Crea la hoja 'Documentos' con todos los registros únicos deduplicados."""
    ws = wb.create_sheet(title="Documentos")

    with (root / "cribado" / "cribado_titulo.csv").open("r", encoding="utf-8-sig", newline="") as fh:
        cribado_rows = list(csv.DictReader(fh))

    dudas_map: dict[str, dict[str, str]] = {}
    dudas_res_path = root / "cribado" / "dudas_resueltas.csv"
    if dudas_res_path.exists():
        with dudas_res_path.open("r", encoding="utf-8-sig", newline="") as fh:
            dudas_map = {r["ID"].strip(): r for r in csv.DictReader(fh)}

    first_cols = [
        "ID", "PX_encontrados", "BDs_encontradas", "Año", "Titulo_Original",
        "Clasificacion_Titulo", "Clasificacion_Resumen", "Decision_Final",
        "Justificacion_Titulo", "Subtema_Sugerido", "DOI", "URL_DOI",
        "URL_Original", "Acceso_Abierto_BD", "Tipo_Documento", "Autores",
        "Revista_o_Conferencia", "Resumen",
    ]
    all_cribado_cols = list(cribado_rows[0].keys()) if cribado_rows else []
    extra_cols = [c for c in all_cribado_cols if c not in first_cols]
    headers = first_cols + extra_cols

    ws.append(headers)
    ws.row_dimensions[1].height = 36
    for c_idx, col_name in enumerate(headers, 1):
        cell = ws.cell(row=1, column=c_idx)
        cell.fill = documentos_header_fill(col_name, fills)
        cell.font = FONT_HEADER_BLACK
        cell.border = BORDER_HEADER
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

    numeric_fields = {"ID", "Año", "Total_apariciones", "Veces_Citado_WoS"}
    wrap_fields = {"Titulo_Original", "Justificacion_Titulo", "Resumen", "Autores", "Revista_o_Conferencia"}

    for row in cribado_rows:
        rec_id = row["ID"].strip()
        cls_title = row.get("Clasificacion_Titulo", "").strip()
        duda_info = dudas_map.get(rec_id)
        cls_resumen = duda_info["Clasificacion_Resumen"] if duda_info else ""
        if cls_title == "INCLUIR":
            decision_final = "INCLUIR (Título)"
        elif cls_title == "DUDA" and cls_resumen == "INCLUIR":
            decision_final = "INCLUIR (Resumen)"
        elif cls_title == "DUDA" and cls_resumen == "EXCLUIR":
            decision_final = "EXCLUIR (Resumen)"
        else:
            decision_final = "EXCLUIR (Título)"

        subtema = duda_info["Subtema_PX"] if (duda_info and cls_resumen == "INCLUIR") else row.get("Subtema_Sugerido", "")
        row_dict = dict(row)
        row_dict["Clasificacion_Resumen"] = cls_resumen
        row_dict["Decision_Final"] = decision_final
        row_dict["Subtema_Sugerido"] = subtema

        out_row = [sanitize_cell(row_dict.get(col, ""), numeric=(col in numeric_fields)) for col in headers]
        ws.append(out_row)
        r_idx = ws.max_row
        for c_idx, col_name in enumerate(headers, 1):
            cell = ws.cell(row=r_idx, column=c_idx)
            cell.font = FONT_BODY
            cell.border = BORDER_CELL
            cell.alignment = Alignment(
                vertical="top",
                horizontal="center" if col_name in numeric_fields else "left",
                wrap_text=(col_name in wrap_fields),
            )

    widths = {
        "ID": 7, "PX_encontrados": 16, "BDs_encontradas": 24, "Año": 8,
        "Titulo_Original": 48, "Clasificacion_Titulo": 18, "Clasificacion_Resumen": 18,
        "Decision_Final": 18, "Justificacion_Titulo": 44, "Subtema_Sugerido": 16,
        "DOI": 26, "URL_DOI": 32, "URL_Original": 32, "Acceso_Abierto_BD": 18,
        "Tipo_Documento": 18, "Autores": 34, "Revista_o_Conferencia": 32, "Resumen": 55,
    }
    for c_idx, col_name in enumerate(headers, 1):
        ws.column_dimensions[get_column_letter(c_idx)].width = widths.get(col_name, 20)

    return len(cribado_rows)


def main() -> None:
    root = resolve_workspace_root()
    protocol_path = root / "protocolo-rsl.md"
    px_labels = extract_protocol_questions(protocol_path) if protocol_path.exists() else {}
    fills = load_palette_fills(root)
    output_xlsx = root / "RSL.xlsx"

    wb = Workbook()
    bd_count = build_bd_sheet(wb, root, px_labels, fills)
    build_busqueda_sheet(wb, root, px_labels, fills)
    docs_count = build_documentos_sheet(wb, root, fills)
    wb.save(output_xlsx)

    check_wb = load_workbook(output_xlsx, read_only=True)
    summary_shapes = {
        name: (check_wb[name].max_row, check_wb[name].max_column)
        for name in check_wb.sheetnames
    }
    check_wb.close()

    print(f"Excel generado: {output_xlsx}")
    print(f"  Hoja 'BD':         {bd_count} registros")
    print("  Hoja 'Busqueda':   búsquedas + totales (SUM / SUMIF) + detalle de duplicados")
    print(f"  Hoja 'Documentos': {docs_count} registros únicos")
    print(f"  Verificación hojas (filas, columnas): {summary_shapes}")


if __name__ == "__main__":
    main()
