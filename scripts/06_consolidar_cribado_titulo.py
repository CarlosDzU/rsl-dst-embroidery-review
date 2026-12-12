#!/usr/bin/env python3
"""Valida los lotes de cribado por título y genera cribado/cribado_titulo.csv.

Validaciones por lote:
  · Existencia de cada cribado/lotes_salida/lote_XX.csv correspondiente a lotes_entrada.
  · Columnas requeridas: N°, Título original, Decisión, Justificación.
  · Correspondencia exacta 1:1 de los N° entre entrada y salida (sin faltantes, extras ni duplicados).
  · Valores válidos en Decisión: INCLUIR, EXCLUIR o DUDA.
  · Justificación no vacía (avisa si supera 15 palabras).

Salida:
  · cribado/cribado_titulo.csv (solo si todos los lotes son válidos).
  · Resumen en consola: conteos por Decisión y por Decisión × Pregunta (origen).
"""
import csv
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIR_ENTRADA = ROOT / "cribado" / "lotes_entrada"
DIR_SALIDA = ROOT / "cribado" / "lotes_salida"
CONSOLIDADO = ROOT / "cribado" / "cribado_titulo.csv"

DECISIONES_VALIDAS = ("INCLUIR", "EXCLUIR", "DUDA")
ORDEN_PX = ["PG", "PD1", "PD2", "PD3", "PD4", "PD5"]
COLS_REQUERIDAS = ["N°", "Título original", "Decisión", "Justificación"]
COLS_CONSOLIDADO = [
    "N°",
    "Título original",
    "Revista",
    "Año de la publicación",
    "Pregunta (origen)",
    "Lote",
    "Decisión",
    "Justificación",
]


def validar_lote(path_entrada: Path, path_salida: Path):
    errores = []
    avisos = []

    with path_entrada.open(encoding="utf-8-sig", newline="") as fh:
        filas_in = list(csv.DictReader(fh))
    in_por_n = {str(f["N°"]).strip(): f for f in filas_in}

    if not path_salida.exists():
        return None, [f"Falta archivo de salida: {path_salida.name}"], avisos

    with path_salida.open(encoding="utf-8-sig", newline="") as fh:
        r = csv.DictReader(fh)
        cols = r.fieldnames or []
        faltan_cols = [c for c in COLS_REQUERIDAS if c not in cols]
        if faltan_cols:
            return None, [f"Faltan columnas requeridas: {faltan_cols}"], avisos
        filas_out = list(r)

    ns_in = [str(f["N°"]).strip() for f in filas_in]
    ns_out = [str(f["N°"]).strip() for f in filas_out]

    conteo_out = Counter(ns_out)
    duplicados = [n for n, c in conteo_out.items() if c > 1]
    if duplicados:
        errores.append(f"N° duplicados en salida: {duplicados}")

    faltantes = sorted(set(ns_in) - set(ns_out), key=lambda x: int(x) if x.isdigit() else x)
    extras = sorted(set(ns_out) - set(ns_in), key=lambda x: int(x) if x.isdigit() else x)
    if faltantes:
        errores.append(f"N° faltantes en salida ({len(faltantes)}): {faltantes[:10]}")
    if extras:
        errores.append(f"N° extras en salida ({len(extras)}): {extras[:10]}")

    registros = []
    for f in filas_out:
        n = str(f["N°"]).strip()
        dec = (f["Decisión"] or "").strip()
        just = (f["Justificación"] or "").strip()
        if dec not in DECISIONES_VALIDAS:
            errores.append(f"N° {n}: decisión inválida '{dec}'")
        if not just:
            errores.append(f"N° {n}: justificación vacía")
        elif len(just.split()) > 15:
            avisos.append(f"N° {n}: justificación con {len(just.split())} palabras (>15)")

        if n in in_por_n:
            ref = in_por_n[n]
            if (f["Título original"] or "").strip() != (ref["Título original"] or "").strip():
                avisos.append(f"N° {n}: diferencia leve en 'Título original' respecto a la entrada")
            registros.append({
                "N°": n,
                "Título original": ref["Título original"],
                "Revista": ref["Revista"],
                "Año de la publicación": ref["Año de la publicación"],
                "Pregunta (origen)": ref["Pregunta (origen)"],
                "Lote": path_entrada.stem,
                "Decisión": dec,
                "Justificación": just,
            })

    return registros, errores, avisos


def main():
    lotes_in = sorted(DIR_ENTRADA.glob("lote_*.csv"))
    if not lotes_in:
        print(f"Error: no hay lotes en {DIR_ENTRADA.relative_to(ROOT)}", file=sys.stderr)
        sys.exit(1)

    todos = []
    lotes_invalidos = {}
    todos_avisos = {}

    for p_in in lotes_in:
        p_out = DIR_SALIDA / p_in.name
        regs, errs, avs = validar_lote(p_in, p_out)
        if errs:
            lotes_invalidos[p_in.name] = errs
        else:
            todos.extend(regs)
        if avs:
            todos_avisos[p_in.name] = avs

    # Verificar si sobran archivos en lotes_salida que no correspondan a lotes_entrada
    nombres_in = {p.name for p in lotes_in}
    extras_dir = sorted(p.name for p in DIR_SALIDA.glob("lote_*.csv") if p.name not in nombres_in)
    if extras_dir:
        print(f"Aviso: archivos extra en lotes_salida no esperados: {extras_dir}")

    if lotes_invalidos:
        print(f"VALIDACIÓN FALLIDA: {len(lotes_invalidos)} lote(s) inválido(s):", file=sys.stderr)
        for nombre, errs in lotes_invalidos.items():
            print(f"  - {nombre}:", file=sys.stderr)
            for e in errs:
                print(f"      * {e}", file=sys.stderr)
        sys.exit(1)

    if todos_avisos:
        print(f"Avisos no bloqueantes en {len(todos_avisos)} lote(s):")
        for nombre, avs in todos_avisos.items():
            for a in avs:
                print(f"  - {nombre}: {a}")

    todos.sort(key=lambda r: int(r["N°"]) if str(r["N°"]).isdigit() else 0)

    with CONSOLIDADO.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS_CONSOLIDADO)
        w.writeheader()
        w.writerows(todos)

    print(f"Lotes validados: {len(lotes_in)} / {len(lotes_in)} (0 inválidos)")
    print(f"Total consolidado: {len(todos)} registros en {CONSOLIDADO.relative_to(ROOT)}")

    por_dec = Counter(r["Decisión"] for r in todos)
    print("\nConteo por Decisión:")
    for d in DECISIONES_VALIDAS:
        pct = 100.0 * por_dec[d] / len(todos) if todos else 0.0
        print(f"  {d:<8} {por_dec[d]:>4}  ({pct:5.1f}%)")
    print(f"  {'TOTAL':<8} {len(todos):>4}")

    # Conteo por Decisión × Pregunta (origen) individual
    matriz = {px: Counter() for px in ORDEN_PX}
    otras_px = set()
    for r in todos:
        preguntas = [p.strip() for p in r["Pregunta (origen)"].split(";") if p.strip()]
        for px in preguntas:
            if px not in matriz:
                matriz[px] = Counter()
                otras_px.add(px)
            matriz[px][r["Decisión"]] += 1

    orden_final = ORDEN_PX + sorted(otras_px)
    print("\nConteo por Decisión × Pregunta (origen) [un registro compartido cuenta en cada pregunta]:")
    print(f"  {'Pregunta':<8} {'INCLUIR':>8} {'DUDA':>8} {'EXCLUIR':>8} {'Total':>8}")
    print("  " + "-" * 44)
    for px in orden_final:
        c = matriz[px]
        tot = sum(c.values())
        print(f"  {px:<8} {c['INCLUIR']:>8} {c['DUDA']:>8} {c['EXCLUIR']:>8} {tot:>8}")


if __name__ == "__main__":
    main()
