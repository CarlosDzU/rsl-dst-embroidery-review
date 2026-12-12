"""Utilidades compartidas y portables para el flujo RSL."""

from __future__ import annotations

import csv
import hashlib
import re
from pathlib import Path

BIB_START_RE = re.compile(r"@([A-Za-z]+)\s*\{\s*([^,\s]+)\s*,")
EXPORT_FILE_RE = re.compile(r"^(p\d+)-([a-z0-9_-]+)\.(csv|bib)$", re.IGNORECASE)

DB_CANONICAL = {
    "ieee": "IEEE CSDL",
    "ieee-results": "IEEE CSDL",
    "csdl": "IEEE CSDL",
    "sd": "ScienceDirect",
    "sciencedirect": "ScienceDirect",
    "wos": "Web of Science",
    "scopus": "Scopus",
}


def resolve_workspace_root() -> Path:
    """Resuelve la raíz del proyecto desde <repo>/scripts/ o desde cwd() si se corre dentro de la skill."""
    here = Path(__file__).resolve().parent
    if "skills" in here.parts:
        return Path.cwd().resolve()
    return here.parent


def file_sha256(path: Path) -> str:
    """Calcula el hash SHA-256 corto (12 hex) para detectar archivos idénticos."""
    return hashlib.sha256(path.read_bytes()).hexdigest()[:12]


def parse_export_filename(filename: str) -> tuple[str, str, str] | None:
    """Extrae (PX, BD_display, db_key) desde nombres como 'p0-wos.bib' o 'p1-ieee-results.csv'."""
    match = EXPORT_FILE_RE.match(filename)
    if not match:
        return None
    px = match.group(1).upper()
    raw_db = match.group(2).lower()
    db_key = "ieee" if raw_db.startswith("ieee") else raw_db
    db_name = DB_CANONICAL.get(raw_db) or DB_CANONICAL.get(db_key) or raw_db.upper()
    return px, db_name, db_key


def parse_bib_fields(body: str) -> dict[str, str]:
    """Extrae pares campo=valor dentro del cuerpo de una entrada BibTeX."""
    fields: dict[str, str] = {}
    i = 0
    n = len(body)
    while i < n:
        while i < n and body[i] in " \t\r\n,":
            i += 1
        if i >= n:
            break
        name_start = i
        while i < n and (body[i].isalnum() or body[i] in "-_"):
            i += 1
        field_name = body[name_start:i].strip().lower()
        while i < n and body[i] in " \t\r\n":
            i += 1
        if i >= n or body[i] != "=":
            while i < n and body[i] != "\n":
                i += 1
            continue
        i += 1
        while i < n and body[i] in " \t\r\n":
            i += 1
        if i >= n:
            break
        if body[i] == "{":
            depth = 1
            i += 1
            val_start = i
            while i < n and depth > 0:
                if body[i] == "{":
                    depth += 1
                elif body[i] == "}":
                    depth -= 1
                i += 1
            val = body[val_start : i - 1]
        elif body[i] == '"':
            i += 1
            val_start = i
            while i < n and body[i] != '"':
                if body[i] == "\\" and i + 1 < n:
                    i += 2
                    continue
                i += 1
            val = body[val_start:i]
            i += 1
        else:
            val_start = i
            while i < n and body[i] not in ",\r\n":
                i += 1
            val = body[val_start:i]
        if field_name:
            fields[field_name] = " ".join(val.split())
    return fields


def parse_bibtex_entries(text: str) -> list[dict[str, str]]:
    """Parser BibTeX balanceado por llaves para extraer entradas y metadatos."""
    entries: list[dict[str, str]] = []
    pos = 0
    n = len(text)
    while pos < n:
        match = BIB_START_RE.search(text, pos)
        if not match:
            break
        entry_type = match.group(1).lower()
        key = match.group(2)
        brace_depth = 1
        idx = match.end()
        body_start = idx
        while idx < n and brace_depth > 0:
            ch = text[idx]
            if ch == "{":
                brace_depth += 1
            elif ch == "}":
                brace_depth -= 1
            idx += 1
        body = text[body_start : idx - 1]
        fields = parse_bib_fields(body)
        fields["_entry_type"] = entry_type
        fields["_citekey"] = key
        entries.append(fields)
        pos = idx
    return entries


def load_csv_records(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    """Carga un CSV exportado omitiendo filas completamente vacías."""
    with path.open("r", encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        header = list(reader.fieldnames or [])
        rows = [row for row in reader if any((v or "").strip() for v in row.values())]
    return header, rows


def load_bib_records(path: Path) -> list[dict[str, str]]:
    """Carga todas las entradas de un archivo BibTeX."""
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    return parse_bibtex_entries(text)


def extract_protocol_questions(protocol_path: Path) -> dict[str, str]:
    """Extrae las preguntas 'Px - [Pregunta Px]' desde la Sección 3 de protocolo-rsl.md."""
    text = protocol_path.read_text(encoding="utf-8")
    labels: dict[str, str] = {}

    p0_block = re.search(r"### 3\.1\.[^\n]*\n+>\s*(.+)", text)
    if p0_block:
        q0 = re.sub(r"\*\*\([PICO]\)\*\*", "", p0_block.group(1))
        q0 = " ".join(q0.replace(" ,", ",").split())
        labels["P0"] = f"P0 - {q0}"

    sub_section = re.search(r"### 3\.2\.(.*?)(?=### 3\.3\.|\Z)", text, re.DOTALL)
    if sub_section:
        sub_pattern = re.compile(
            r"\*\*(P\d+)(?:\s*\([^)]*\))?:\*\*\s*\n\s*(.+)",
            re.MULTILINE,
        )
        for m in sub_pattern.finditer(sub_section.group(1)):
            px = m.group(1).upper()
            q = " ".join(m.group(2).split())
            labels[px] = f"{px} - {q}"

    return labels


def extract_protocol_queries(protocol_path: Path) -> dict[tuple[str, str], str]:
    """Extrae las cadenas de búsqueda de la Sección 5 de protocolo-rsl.md."""
    text = protocol_path.read_text(encoding="utf-8")
    section_pattern = re.compile(r"^### 5\.\d+\.\s+(P\d+)\b", re.MULTILINE)
    matches = list(section_pattern.finditer(text))
    queries: dict[tuple[str, str], str] = {}

    for idx, m in enumerate(matches):
        px = m.group(1).upper()
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        block = text[start:end]

        # Bloques simples "- **<Nombre BD> ...:**\n```text ... ```"
        for bd_match in re.finditer(
            r"^-\s+\*\*([^:*]+?)(?:\s*\([^)]*\))?:\*\*\s*\n\s*```text\s*(.*?)\s*```",
            block,
            re.MULTILINE | re.DOTALL,
        ):
            raw_bd = bd_match.group(1).strip()
            q_text = " ".join(bd_match.group(2).split())
            if "IEEE" in raw_bd.upper():
                queries[(px, "IEEE CSDL")] = q_text
            elif "WEB OF SCIENCE" in raw_bd.upper():
                queries[(px, "Web of Science")] = q_text
            elif "SCOPUS" in raw_bd.upper():
                queries[(px, "Scopus")] = q_text
            else:
                queries[(px, raw_bd)] = q_text

        # Bloques multi-campo de ScienceDirect
        sd_kw_m = re.search(
            r"\*Title, abstract or author-specified keywords\*.*?```text\s*(.*?)\s*```",
            block,
            re.DOTALL,
        )
        sd_terms_m = re.search(
            r"\*Find articles with these terms\*.*?```text\s*(.*?)\s*```",
            block,
            re.DOTALL,
        )
        if sd_kw_m and sd_terms_m:
            kw = " ".join(sd_kw_m.group(1).split())
            terms = " ".join(sd_terms_m.group(1).split())
            queries[(px, "ScienceDirect")] = (
                f"Title, abstract or author-specified keywords: {kw} | "
                f"Find articles with these terms: {terms}"
            )

    return queries


def extract_protocol_filters(protocol_path: Path) -> dict[str, str]:
    """Extrae filtros documentados en la Sección 6.1 de protocolo-rsl.md si existen."""
    if not protocol_path.exists():
        return {}
    text = protocol_path.read_text(encoding="utf-8")
    sec = re.search(r"### 6\.1\.(.*?)(?=###|\Z)", text, re.DOTALL)
    if not sec:
        return {}
    filters: dict[str, str] = {}
    for m in re.finditer(r"-\s+\*\*([^:*]+):\*\*\s*`?([^`\n]+)`?", sec.group(1)):
        filters[m.group(1).strip()] = m.group(2).strip()
    return filters
