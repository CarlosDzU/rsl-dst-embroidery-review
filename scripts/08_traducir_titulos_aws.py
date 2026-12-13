#!/usr/bin/env python3
"""Traduce los títulos de Plantilla-BD.csv al español usando AWS Translate.

- Lee credenciales desde .env (aws_access_key_id, aws_secret_access_key,
  opcionalmente aws_default_region; por defecto us-east-1).
- Reutiliza la terminología personalizada ('rsl-bordado-es') en AWS Translate.
- Traduce en lotes (guardado incremental en Plantilla-BD.csv para ser reanudable)
  solo los registros con 'Título original' no vacío y
  'Título Original traducido (Si corresponde - o sea corresponde si esta en otro idioma)' vacío.
"""
import csv
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import boto3

ROOT = Path(__file__).resolve().parent.parent
ENV_PATH = ROOT / ".env"
BD_PATH = ROOT / "Plantilla-BD.csv"
TERMINOLOGY_NAME = "rsl-bordado-es"
COL_TITULO = "Título original"
COL_TRAD = "Título Original traducido (Si corresponde - o sea corresponde si esta en otro idioma)"
TAMANO_LOTE = 50
MAX_WORKERS = 8


def cargar_env(path: Path) -> dict:
    env = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            env[k.strip().upper()] = v.strip().strip('"').strip("'")
    return env


def main():
    env = cargar_env(ENV_PATH)
    session = boto3.Session(
        aws_access_key_id=env["AWS_ACCESS_KEY_ID"],
        aws_secret_access_key=env["AWS_SECRET_ACCESS_KEY"],
        region_name=env.get("AWS_DEFAULT_REGION", "us-east-1"),
    )
    translate = session.client("translate")

    with BD_PATH.open(encoding="utf-8-sig", newline="") as fh:
        r = csv.DictReader(fh)
        cols = r.fieldnames
        rows = list(r)

    pendientes = [
        i for i, row in enumerate(rows)
        if row[COL_TITULO].strip() and not row[COL_TRAD].strip()
    ]
    print(f"Total filas: {len(rows)} | Títulos pendientes por traducir: {len(pendientes)}")
    if not pendientes:
        return

    def traducir_uno(idx: int):
        texto = rows[idx][COL_TITULO].strip()
        resp = translate.translate_text(
            Text=texto[:9500],
            SourceLanguageCode="auto",
            TargetLanguageCode="es",
            TerminologyNames=[TERMINOLOGY_NAME],
        )
        # Si ya estaba en español, no duplicar
        if resp.get("SourceLanguageCode") == "es":
            return idx, ""
        return idx, resp["TranslatedText"]

    traducidos = 0
    ya_es = 0
    errores = 0
    for inicio in range(0, len(pendientes), TAMANO_LOTE):
        lote = pendientes[inicio : inicio + TAMANO_LOTE]
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
            futs = [ex.submit(traducir_uno, idx) for idx in lote]
            for fut in as_completed(futs):
                try:
                    idx, txt = fut.result()
                    if txt:
                        rows[idx][COL_TRAD] = txt
                        traducidos += 1
                    else:
                        ya_es += 1
                except Exception as e:
                    errores += 1
                    print(f"Error traduciendo fila: {e}")

        with BD_PATH.open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=cols)
            w.writeheader()
            w.writerows(rows)
        print(f"  Lote {inicio // TAMANO_LOTE + 1}: {traducidos} traducidos, {ya_es} ya en español (errores: {errores})")

    print(f"Finalizado: {traducidos} títulos traducidos, {ya_es} ya en español, {errores} errores.")


if __name__ == "__main__":
    main()
