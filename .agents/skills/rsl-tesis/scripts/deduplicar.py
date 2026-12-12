"""Deduplica los registros exportados en export/ y genera CSVs auditables en cribado/."""

from __future__ import annotations

import csv
import difflib
import html
import re
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

from export_utils import (
    load_bib_records,
    load_csv_records,
    parse_export_filename,
    resolve_workspace_root,
)

DB_PRIORITY = {
    "Web of Science": 1,
    "Scopus": 2,
    "ScienceDirect": 3,
    "IEEE CSDL": 4,
}

DOI_PREFIX_RE = re.compile(r"^(https?://(dx\.)?doi\.org/|doi:\s*)", re.IGNORECASE)
LATEX_CMD_RE = re.compile(r"\\[a-zA-Z]+\s*")
NON_ALNUM_RE = re.compile(r"[^a-z0-9\s]+")

OUT_HEADERS = [
    "ID",
    "PX_encontrados",
    "BDs_encontradas",
    "Archivos_origen",
    "Total_apariciones",
    "Criterio_dedup",
    "Fuente_maestra",
    "Año",
    "DOI",
    "URL_DOI",
    "URL_Original",
    "Acceso_Abierto_BD",
    "Tipo_Documento",
    "Titulo_Original",
    "Autores",
    "Afiliaciones",
    "Direccion_WoS",
    "Resumen",
    "Palabras_Clave_Autor",
    "Keywords_Plus_WoS",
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
    "Idioma",
    "Areas_Investigacion",
    "Categorias_WoS",
    "Indice_WoS",
    "Veces_Citado_WoS",
    "Unique_ID_WoS",
    "Nota_SD",
]


@dataclass
class RawRecord:
    """Registro normalizado proveniente de un archivo en export/."""

    raw_id: int
    px: str
    db: str
    source_file: str
    doi_norm: str
    title_norm: str
    first_author_surname: str
    year: str
    data: dict[str, str]


@dataclass
class MergedCluster:
    """Grupo de registros que representan un mismo documento único."""

    master: RawRecord
    members: list[RawRecord] = field(default_factory=list)
    criteria: set[str] = field(default_factory=set)


def clean_text(value: str) -> str:
    """Decodifica entidades HTML, limpia llaves BibTeX y normaliza espacios."""
    text = html.unescape(value).replace("{", "").replace("}", "")
    return " ".join(text.split()).strip()


def normalize_doi(doi: str) -> str:
    """Normaliza un DOI removiendo URLs/prefijos y pasando a minúsculas."""
    cleaned = DOI_PREFIX_RE.sub("", doi.strip())
    return cleaned.strip().rstrip(".").lower()


def normalize_title(title: str) -> str:
    """Normaliza un título para comparación exacta."""
    text = html.unescape(title)
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = LATEX_CMD_RE.sub(" ", text)
    text = text.replace("{", "").replace("}", "").replace("&", " and ")
    text = text.lower()
    text = NON_ALNUM_RE.sub(" ", text)
    return " ".join(text.split())


def extract_first_author_surname(authors: str) -> str:
    """Extrae el apellido normalizado del primer autor."""
    if not authors.strip():
        return ""
    first = re.split(r"\s+and\s+|;", authors, maxsplit=1, flags=re.IGNORECASE)[0].strip()
    if "," in first:
        surname = first.split(",", 1)[0].strip()
    else:
        parts = first.split()
        surname = parts[-1] if parts else ""
    surname = unicodedata.normalize("NFKD", surname)
    surname = "".join(ch for ch in surname if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]", "", surname.lower())


def parse_year(raw_year: str) -> int | None:
    """Convierte el campo año a entero si contiene 4 dígitos válidos."""
    m = re.search(r"\b(19\d{2}|20\d{2})\b", raw_year or "")
    return int(m.group(1)) if m else None


def years_compatible(y1: str, y2: str) -> bool:
    """Verifica compatibilidad de años (permite ±1 por Early Access vs publicación)."""
    i1, i2 = parse_year(y1), parse_year(y2)
    if i1 is None or i2 is None:
        return True
    return abs(i1 - i2) <= 1


def first_non_empty(mapping: dict[str, str], keys: list[str]) -> str:
    """Devuelve el primer valor no vacío probando claves en orden."""
    lowered = {k.lower().strip(): v for k, v in mapping.items()}
    for k in keys:
        val = lowered.get(k.lower(), "")
        if val and val.strip():
            return clean_text(val)
    return ""


def record_from_csv(raw_id: int, px: str, db_name: str, source_file: str, row: dict[str, str]) -> RawRecord:
    """Mapea una fila CSV (IEEE CSDL, Scopus u otro) al esquema unificado."""
    title = first_non_empty(row, ["Title", "Document Title", "Article Title"])
    doi = normalize_doi(first_non_empty(row, ["DOI"]))
    authors = first_non_empty(row, ["Authors", "Author full names", "Author"])
    year = first_non_empty(row, ["Year", "Publication Year"])
    oa_val = first_non_empty(row, ["Open Access", "OA"])
    data = {
        "Año": year,
        "DOI": doi,
        "URL_DOI": f"https://doi.org/{doi}" if doi else "",
        "URL_Original": first_non_empty(row, ["Link", "URL", "PDF Link"]),
        "Acceso_Abierto_BD": oa_val,
        "Tipo_Documento": first_non_empty(row, ["Category", "Document Type", "Type"]),
        "Titulo_Original": title,
        "Autores": authors,
        "Afiliaciones": first_non_empty(row, ["Affiliations", "Author Affiliations"]),
        "Direccion_WoS": "",
        "Resumen": first_non_empty(row, ["Abstract"]),
        "Palabras_Clave_Autor": first_non_empty(row, ["Author Keywords", "Keywords"]),
        "Keywords_Plus_WoS": first_non_empty(row, ["Index Keywords"]),
        "Revista_o_Conferencia": first_non_empty(row, ["Publication", "Source title", "Publication Title"]),
        "Revista_ISO": first_non_empty(row, ["Abbreviated Source Title"]),
        "Editorial": first_non_empty(row, ["Publisher"]) or ("IEEE Computer Society" if db_name == "IEEE CSDL" else ""),
        "ISSN": first_non_empty(row, ["ISSN"]),
        "eISSN": first_non_empty(row, ["EISSN"]),
        "Volumen": first_non_empty(row, ["Volume"]),
        "Numero": first_non_empty(row, ["Issue"]),
        "Paginas": first_non_empty(row, ["Pages", "Page start"]),
        "Numero_Articulo": first_non_empty(row, ["Art. No.", "Article Number"]),
        "Mes": "",
        "Early_Access_Date": "",
        "Idioma": first_non_empty(row, ["Language", "Language of Original Document"]) or "English",
        "Areas_Investigacion": "",
        "Categorias_WoS": "",
        "Indice_WoS": "",
        "Veces_Citado_WoS": first_non_empty(row, ["Cited by"]),
        "Unique_ID_WoS": first_non_empty(row, ["EID"]),
        "Nota_SD": "",
    }
    return RawRecord(
        raw_id=raw_id,
        px=px,
        db=db_name,
        source_file=source_file,
        doi_norm=doi,
        title_norm=normalize_title(title),
        first_author_surname=extract_first_author_surname(authors),
        year=year,
        data=data,
    )


def record_from_bib(raw_id: int, px: str, db_name: str, source_file: str, entry: dict[str, str]) -> RawRecord:
    """Mapea una entrada BibTeX (Web of Science, ScienceDirect, Scopus, etc.) al esquema unificado."""
    title = clean_text(entry.get("title", ""))
    doi = normalize_doi(entry.get("doi", ""))
    authors = clean_text(entry.get("author", ""))
    year = clean_text(entry.get("year", ""))
    oa_val = clean_text(entry.get("oa", ""))
    if not oa_val and db_name == "ScienceDirect":
        oa_val = "Open access"
    editorial = clean_text(entry.get("publisher", "")) or ("Elsevier" if db_name == "ScienceDirect" else "")
    data = {
        "Año": year,
        "DOI": doi,
        "URL_DOI": f"https://doi.org/{doi}" if doi else "",
        "URL_Original": clean_text(entry.get("url", "")),
        "Acceso_Abierto_BD": oa_val,
        "Tipo_Documento": clean_text(entry.get("type", "") or entry.get("_entry_type", "")),
        "Titulo_Original": title,
        "Autores": authors,
        "Afiliaciones": clean_text(entry.get("affiliations", "") or entry.get("affiliation", "")),
        "Direccion_WoS": clean_text(entry.get("address", "")),
        "Resumen": clean_text(entry.get("abstract", "")),
        "Palabras_Clave_Autor": clean_text(entry.get("keywords", "") or entry.get("author_keywords", "")),
        "Keywords_Plus_WoS": clean_text(entry.get("keywords-plus", "")),
        "Revista_o_Conferencia": clean_text(entry.get("journal", "") or entry.get("booktitle", "")),
        "Revista_ISO": clean_text(entry.get("journal-iso", "")),
        "Editorial": editorial,
        "ISSN": clean_text(entry.get("issn", "")),
        "eISSN": clean_text(entry.get("eissn", "")),
        "Volumen": clean_text(entry.get("volume", "")),
        "Numero": clean_text(entry.get("number", "")),
        "Paginas": clean_text(entry.get("pages", "")),
        "Numero_Articulo": clean_text(entry.get("article-number", "")),
        "Mes": clean_text(entry.get("month", "")),
        "Early_Access_Date": clean_text(entry.get("earlyaccessdate", "")),
        "Idioma": clean_text(entry.get("language", "")) or "English",
        "Areas_Investigacion": clean_text(entry.get("research-areas", "")),
        "Categorias_WoS": clean_text(entry.get("web-of-science-categories", "")),
        "Indice_WoS": clean_text(entry.get("web-of-science-index", "")),
        "Veces_Citado_WoS": clean_text(entry.get("times-cited", "")),
        "Unique_ID_WoS": clean_text(entry.get("unique-id", "")),
        "Nota_SD": clean_text(entry.get("note", "")),
    }
    return RawRecord(
        raw_id=raw_id,
        px=px,
        db=db_name,
        source_file=source_file,
        doi_norm=doi,
        title_norm=normalize_title(title),
        first_author_surname=extract_first_author_surname(authors),
        year=year,
        data=data,
    )


def load_all_raw_records(export_dir: Path) -> list[RawRecord]:
    """Carga todos los registros de export/ ordenados por (PX, BD)."""
    parsed_files: list[tuple[int, str, str, Path]] = []
    for path in sorted(export_dir.iterdir()):
        if path.suffix not in {".csv", ".bib"}:
            continue
        parsed = parse_export_filename(path.name)
        if parsed is None:
            continue
        px, db_name, _ = parsed
        parsed_files.append((int(px[1:]), db_name, px, path))

    parsed_files.sort(key=lambda item: (item[0], item[1], item[3].name))

    records: list[RawRecord] = []
    raw_id = 1
    for _, db_name, px, path in parsed_files:
        if path.suffix == ".csv":
            _, rows = load_csv_records(path)
            for row in rows:
                records.append(record_from_csv(raw_id, px, db_name, path.name, row))
                raw_id += 1
        elif path.suffix == ".bib":
            for entry in load_bib_records(path):
                records.append(record_from_bib(raw_id, px, db_name, path.name, entry))
                raw_id += 1
    return records


def completeness_score(rec: RawRecord) -> tuple[int, int]:
    """Puntaje para elegir el registro maestro: prioridad BD y cantidad de campos llenos."""
    non_empty = sum(1 for v in rec.data.values() if v)
    return (-DB_PRIORITY.get(rec.db, 99), non_empty)


def merge_cluster_data(cluster: MergedCluster) -> dict[str, str]:
    """Combina campos de todos los miembros priorizando el maestro y rellenando vacíos."""
    ordered = sorted(cluster.members, key=completeness_score, reverse=True)
    master = ordered[0]
    cluster.master = master
    merged = dict(master.data)

    for member in ordered[1:]:
        for key, val in member.data.items():
            if not merged.get(key) and val:
                merged[key] = val

    return merged


def deduplicate(records: list[RawRecord]) -> tuple[list[MergedCluster], list[tuple[RawRecord, RawRecord, str]]]:
    """Ejecuta deduplicación por DOI exacto y Título normalizado exacto."""
    clusters: list[MergedCluster] = []
    doi_index: dict[str, MergedCluster] = {}
    title_index: dict[str, MergedCluster] = {}
    audit_merges: list[tuple[RawRecord, RawRecord, str]] = []
    doi_title_alerts: list[tuple[RawRecord, RawRecord, float]] = []
    title_conflict_alerts: list[tuple[RawRecord, RawRecord, str]] = []

    ordered_records = sorted(records, key=lambda r: (DB_PRIORITY.get(r.db, 99), r.raw_id))

    for rec in ordered_records:
        matched_cluster: MergedCluster | None = None
        match_reason = ""

        if rec.doi_norm and rec.doi_norm in doi_index:
            matched_cluster = doi_index[rec.doi_norm]
            match_reason = "DOI exacto"
            sim = difflib.SequenceMatcher(None, matched_cluster.master.title_norm, rec.title_norm).ratio()
            if sim < 0.70:
                doi_title_alerts.append((matched_cluster.master, rec, sim))

        elif rec.title_norm and rec.title_norm in title_index:
            cand = title_index[rec.title_norm]
            same_year = years_compatible(cand.master.year, rec.year)
            same_author = (
                not cand.master.first_author_surname
                or not rec.first_author_surname
                or cand.master.first_author_surname == rec.first_author_surname
            )
            if same_year and same_author:
                matched_cluster = cand
                match_reason = "Titulo exacto"
            else:
                title_conflict_alerts.append(
                    (
                        cand.master,
                        rec,
                        f"year=({cand.master.year} vs {rec.year}), author=({cand.master.first_author_surname} vs {rec.first_author_surname})",
                    )
                )

        if matched_cluster is not None:
            matched_cluster.members.append(rec)
            matched_cluster.criteria.add(match_reason)
            audit_merges.append((matched_cluster.master, rec, match_reason))
            if rec.doi_norm and rec.doi_norm not in doi_index:
                doi_index[rec.doi_norm] = matched_cluster
            if rec.title_norm and rec.title_norm not in title_index:
                title_index[rec.title_norm] = matched_cluster
        else:
            new_cluster = MergedCluster(master=rec, members=[rec])
            clusters.append(new_cluster)
            if rec.doi_norm:
                doi_index[rec.doi_norm] = new_cluster
            if rec.title_norm:
                title_index[rec.title_norm] = new_cluster

    if doi_title_alerts:
        print(f"\nALERTA - Mismo DOI con título divergente ({len(doi_title_alerts)}):")
        for m, r, sim in doi_title_alerts:
            print(f"  DOI={r.doi_norm} sim={sim:.2f} | {m.data['Titulo_Original']} <-> {r.data['Titulo_Original']}")

    if title_conflict_alerts:
        print(f"\nALERTA - Mismo título con conflicto de año/autor ({len(title_conflict_alerts)}):")
        for m, r, reason in title_conflict_alerts:
            print(f"  {reason} | {m.data['Titulo_Original']}")

    return clusters, audit_merges


def write_outputs(
    out_dir: Path,
    clusters: list[MergedCluster],
    audit_merges: list[tuple[RawRecord, RawRecord, str]],
) -> None:
    """Escribe deduplicados.csv y duplicados_auditoria.csv en cribado/."""
    out_dir.mkdir(parents=True, exist_ok=True)

    def cluster_sort_key(c: MergedCluster) -> tuple[str, str, str]:
        pxs = sorted({m.px for m in c.members}, key=lambda x: int(x[1:]))
        merged = merge_cluster_data(c)
        return (pxs[0], merged.get("Año", ""), merged.get("Titulo_Original", "").lower())

    clusters_sorted = sorted(clusters, key=cluster_sort_key)

    dedup_path = out_dir / "deduplicados.csv"
    with dedup_path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(OUT_HEADERS)
        for idx, cluster in enumerate(clusters_sorted, 1):
            merged = merge_cluster_data(cluster)
            pxs = "; ".join(sorted({m.px for m in cluster.members}, key=lambda x: int(x[1:])))
            bds = "; ".join(sorted({m.db for m in cluster.members}))
            files = "; ".join(sorted({m.source_file for m in cluster.members}))
            criterio = "; ".join(sorted(cluster.criteria)) if cluster.criteria else "Unico"
            row = [
                idx,
                pxs,
                bds,
                files,
                len(cluster.members),
                criterio,
                cluster.master.db,
                merged["Año"],
                merged["DOI"],
                merged["URL_DOI"],
                merged["URL_Original"],
                merged["Acceso_Abierto_BD"],
                merged["Tipo_Documento"],
                merged["Titulo_Original"],
                merged["Autores"],
                merged["Afiliaciones"],
                merged["Direccion_WoS"],
                merged["Resumen"],
                merged["Palabras_Clave_Autor"],
                merged["Keywords_Plus_WoS"],
                merged["Revista_o_Conferencia"],
                merged["Revista_ISO"],
                merged["Editorial"],
                merged["ISSN"],
                merged["eISSN"],
                merged["Volumen"],
                merged["Numero"],
                merged["Paginas"],
                merged["Numero_Articulo"],
                merged["Mes"],
                merged["Early_Access_Date"],
                merged["Idioma"],
                merged["Areas_Investigacion"],
                merged["Categorias_WoS"],
                merged["Indice_WoS"],
                merged["Veces_Citado_WoS"],
                merged["Unique_ID_WoS"],
                merged["Nota_SD"],
            ]
            writer.writerow(row)

    audit_path = out_dir / "duplicados_auditoria.csv"
    with audit_path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(
            [
                "Criterio",
                "DOI",
                "Archivo_Conservado",
                "BD_Conservada",
                "PX_Conservado",
                "Titulo_Conservado",
                "Archivo_Fusionado",
                "BD_Fusionada",
                "PX_Fusionado",
                "Titulo_Fusionado",
            ]
        )
        for master, dup, reason in audit_merges:
            writer.writerow(
                [
                    reason,
                    dup.doi_norm or master.doi_norm,
                    master.source_file,
                    master.db,
                    master.px,
                    master.data["Titulo_Original"],
                    dup.source_file,
                    dup.db,
                    dup.px,
                    dup.data["Titulo_Original"],
                ]
            )


def main() -> None:
    root = resolve_workspace_root()
    records = load_all_raw_records(root / "export")
    clusters, audit_merges = deduplicate(records)
    out_dir = root / "cribado"
    write_outputs(out_dir, clusters, audit_merges)

    by_doi = sum(1 for _, _, r in audit_merges if r == "DOI exacto")
    by_title = sum(1 for _, _, r in audit_merges if r == "Titulo exacto")
    intra_db = sum(1 for m, d, _ in audit_merges if m.db == d.db)
    inter_db = sum(1 for m, d, _ in audit_merges if m.db != d.db)

    missing_doi = sum(1 for c in clusters if not c.master.doi_norm)
    missing_year = sum(1 for c in clusters if not merge_cluster_data(c)["Año"])

    print(f"Registros brutos leídos:   {len(records)}")
    print(f"Duplicados eliminados:     {len(audit_merges)} (DOI={by_doi}, Título={by_title})")
    print(f"  - Intra-BD (entre PX):   {intra_db}")
    print(f"  - Inter-BD (entre BDs):  {inter_db}")
    print(f"Registros únicos finales:  {len(clusters)}")
    print(f"Únicos sin DOI:            {missing_doi}")
    print(f"Únicos sin Año:            {missing_year}")
    print(f"\nGenerados en {out_dir}: deduplicados.csv, duplicados_auditoria.csv")


if __name__ == "__main__":
    main()
