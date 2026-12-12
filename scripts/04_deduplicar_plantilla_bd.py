#!/usr/bin/env python3
"""Elimina duplicados de Plantilla-BD.csv.

Detección (determinista, en dos pasadas, agrupando con union-find):
  1. DOI normalizado exacto.
  2. Título normalizado exacto (minúsculas, sin acentos ni puntuación) con año
     compatible (diferencia ≤ 1 o año vacío en alguno de los dos).

Elección del registro que se conserva en cada grupo: el que aporta más datos.
  · 1.º criterio: más columnas con datos.
  · 2.º criterio: más caracteres en total (p. ej., resumen más completo).
  · 3.º criterio: N° más bajo (orden original).
En el registro conservado, "Pregunta (origen)" y "Clave BibTeX" pasan a reunir los
valores de todo el grupo (separados por "; "), para no perder la trazabilidad
por pregunta. Los campos vacíos del conservado se completan con los de sus duplicados.

Salidas:
  · cribado/Plantilla-BD_antes_dedup.csv: copia exacta de la entrada (solo la primera vez).
  · Plantilla-BD.csv: deduplicado y renumerado (N° 1..n).
  · cribado/duplicados_auditoria.csv: cada registro eliminado, con el que lo sustituye
    (N° referidos a la copia previa) y el criterio de coincidencia.
"""
import csv
import re
import shutil
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENTRADA = ROOT / "Plantilla-BD.csv"
CRIBADO = ROOT / "cribado"
COPIA = CRIBADO / "Plantilla-BD_antes_dedup.csv"
AUDITORIA = CRIBADO / "duplicados_auditoria.csv"
COLS_UNION = ["Pregunta (origen)", "Clave BibTeX"]
ORDEN_PX = ["PG", "PD1", "PD2", "PD3", "PD4", "PD5"]


def col(cols, prefijo):
    return next(c for c in cols if c.startswith(prefijo))


def norm_doi(v: str) -> str:
    v = (v or "").strip().lower()
    v = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:\s*)", "", v)
    return v if v.startswith("10.") else ""


def norm_titulo(v: str) -> str:
    v = unicodedata.normalize("NFKD", (v or "").lower())
    v = "".join(ch for ch in v if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]+", "", v)


def anio(v: str):
    m = re.search(r"\d{4}", v or "")
    return int(m.group(0)) if m else None


class UF:
    def __init__(self, n):
        self.p = list(range(n))

    def find(self, x):
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a != b:
            self.p[max(a, b)] = min(a, b)


def riqueza(fila, cols_datos):
    llenas = sum(1 for c in cols_datos if str(fila[c]).strip())
    chars = sum(len(str(fila[c])) for c in cols_datos)
    return (llenas, chars)


def unir(valores, orden=None):
    vistos = []
    for v in valores:
        for x in str(v).split(";"):
            x = x.strip()
            if x and x not in vistos:
                vistos.append(x)
    if orden:
        vistos.sort(key=lambda x: orden.index(x) if x in orden else len(orden))
    return "; ".join(vistos)


def main():
    CRIBADO.mkdir(exist_ok=True)
    with ENTRADA.open(encoding="utf-8-sig", newline="") as fh:
        r = csv.DictReader(fh)
        cols, filas = r.fieldnames, list(r)
    if COPIA.exists():  # conservar la primera copia (la original, sin deduplicar)
        print(f"Aviso: {COPIA.relative_to(ROOT)} ya existe; no se sobrescribe.")
    else:
        shutil.copyfile(ENTRADA, COPIA)

    c_n, c_doi, c_tit, c_anio = (col(cols, k) for k in ("N°", "URL (doi)", "Título original", "Año"))
    cols_datos = [c for c in cols if c not in [c_n] + COLS_UNION]
    uf = UF(len(filas))

    # Pasada 1: DOI
    por_doi = {}
    for i, f in enumerate(filas):
        d = norm_doi(f[c_doi])
        if d:
            if d in por_doi:
                uf.union(por_doi[d], i)
            else:
                por_doi[d] = i
    # Pasada 2: título + año compatible
    por_tit = {}
    for i, f in enumerate(filas):
        t = norm_titulo(f[c_tit])
        if len(t) < 15:  # títulos demasiado cortos o vacíos: no se emparejan por título
            continue
        for j in por_tit.get(t, []):
            a, b = anio(filas[i][c_anio]), anio(filas[j][c_anio])
            if a is None or b is None or abs(a - b) <= 1:
                uf.union(j, i)
                break
        por_tit.setdefault(t, []).append(i)

    grupos = {}
    for i in range(len(filas)):
        grupos.setdefault(uf.find(i), []).append(i)

    salida, auditoria = [], []
    for raiz in sorted(grupos):
        idx = grupos[raiz]
        mejor = max(idx, key=lambda i: (*riqueza(filas[i], cols_datos), -i))
        fila = dict(filas[mejor])
        otros = [i for i in idx if i != mejor]
        for i in otros:  # completar huecos del conservado
            for c in cols_datos:
                if not str(fila[c]).strip() and str(filas[i][c]).strip():
                    fila[c] = filas[i][c]
        if otros:
            fila["Pregunta (origen)"] = unir((filas[i]["Pregunta (origen)"] for i in idx), ORDEN_PX)
            fila["Clave BibTeX"] = unir(filas[i]["Clave BibTeX"] for i in [mejor] + otros)
        for i in otros:
            auditoria.append({
                "N° eliminado": filas[i][c_n],
                "Base eliminada": filas[i][col(cols, "BASE DE DATOS")],
                "Pregunta eliminada": filas[i]["Pregunta (origen)"],
                "Clave eliminada": filas[i]["Clave BibTeX"],
                "N° conservado": filas[mejor][c_n],
                "Base conservada": filas[mejor][col(cols, "BASE DE DATOS")],
                "Criterio": "DOI" if norm_doi(filas[i][c_doi]) and norm_doi(filas[i][c_doi]) == norm_doi(filas[mejor][c_doi]) else "Título + año",
                "Columnas con datos (eliminado / conservado)": f"{riqueza(filas[i], cols_datos)[0]} / {riqueza(filas[mejor], cols_datos)[0]}",
                "Título": filas[i][c_tit],
            })
        salida.append(fila)

    for n, f in enumerate(salida, 1):
        f[c_n] = n
    with ENTRADA.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(salida)
    with AUDITORIA.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(auditoria[0].keys()) if auditoria else ["N° eliminado"])
        w.writeheader()
        w.writerows(auditoria)

    por_criterio = {}
    for a in auditoria:
        por_criterio[a["Criterio"]] = por_criterio.get(a["Criterio"], 0) + 1
    print(f"Entrada: {len(filas)} registros (copia en {COPIA.relative_to(ROOT)})")
    print(f"Duplicados eliminados: {len(auditoria)} {por_criterio}")
    print(f"Salida: {len(salida)} registros únicos en {ENTRADA.relative_to(ROOT)}")
    print(f"Auditoría: {AUDITORIA.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
