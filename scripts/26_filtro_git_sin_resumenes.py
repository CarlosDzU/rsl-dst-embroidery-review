#!/usr/bin/env python3
"""Filtro git que quita las columnas de resumen de los CSV antes de guardarlos en el repositorio.

Los resúmenes pertenecen a las editoriales: en disco, Plantilla-BD.csv los conserva (los usan los scripts 07, 16,
17 y 24), pero git solo guarda la versión sin ellos. Dos usos:

1. Filtro "clean" (configurado en .gitattributes + .git/config; lee stdin y escribe stdout):
     git config filter.sinresumenes.clean "python3 scripts/26_filtro_git_sin_resumenes.py"
     git config filter.sinresumenes.smudge cat
     git config filter.sinresumenes.required true
2. Función quitar_resumenes(bytes) -> bytes, usada como --blob-callback de git filter-repo al reescribir el historial.

Solo modifica CSV con filas de datos cuya cabecera contiene alguna columna de RESUMEN; cualquier otro contenido pasa sin cambios.
Conserva BOM y fin de línea (CRLF/LF).
"""
import csv
import io
import sys

RESUMEN = {"Resumen", "Resumen Traducido (Si corresponde)", "Abstract"}


def quitar_resumenes(datos: bytes) -> bytes:
    try:
        texto = datos.decode("utf-8")
    except UnicodeDecodeError:
        return datos
    bom = texto.startswith("﻿")
    cuerpo = texto[1:] if bom else texto
    primera = cuerpo.split("\n", 1)[0]
    if not any(c in primera for c in RESUMEN):
        return datos
    filas = list(csv.reader(io.StringIO(cuerpo, newline="")))
    if len(filas) < 2 or not (RESUMEN & set(filas[0])):  # plantillas vacías: sin cambios
        return datos
    quedan = [i for i, c in enumerate(filas[0]) if c not in RESUMEN]
    fin = "\r\n" if "\r\n" in primera + "\n" and primera.endswith("\r") else "\n"
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator=fin)
    for f in filas:
        w.writerow([f[i] if i < len(f) else "" for i in quedan])
    return (("﻿" if bom else "") + buf.getvalue()).encode("utf-8")


if __name__ == "__main__":
    sys.stdout.buffer.write(quitar_resumenes(sys.stdin.buffer.read()))
