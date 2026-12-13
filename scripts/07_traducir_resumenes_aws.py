#!/usr/bin/env python3
"""Traduce los resúmenes de Plantilla-BD.csv al español usando AWS Translate.

- Lee credenciales desde .env (aws_access_key_id, aws_secret_access_key,
  opcionalmente aws_default_region; por defecto us-east-1).
- Registra/actualiza una terminología personalizada ('rsl-bordado-es') en AWS
  Translate para unificar términos técnicos de bordado computarizado y CAD/CAM.
- Traduce en lotes (guardado incremental en Plantilla-BD.csv para ser reanudable)
  solo los registros con 'Resumen' no vacío y 'Resumen Traducido (Si corresponde)' vacío.
"""
import csv
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import boto3

ROOT = Path(__file__).resolve().parent.parent
ENV_PATH = ROOT / ".env"
BD_PATH = ROOT / "Plantilla-BD.csv"
TERMINOLOGY_NAME = "rsl-bordado-es"
TAMANO_LOTE = 50
MAX_WORKERS = 8

# Terminología personalizada (en -> es) para evitar inconsistencias detectadas
TERMINOLOGIA_CSV = "\n".join([
    "en,es",
    "DST,DST",
    "DST file,archivo DST",
    "DST files,archivos DST",
    "Tajima,Tajima",
    "satin stitch,puntada satén",
    "Satin stitch,Puntada satén",
    "stitch path,trayectoria de puntada",
    "stitch generation,generación de puntadas",
    "embroidery digitizing,digitalización de bordados",
    "embroidery digitization,digitalización de bordados",
    "computerized embroidery,bordado computarizado",
    "machine embroidery,bordado a máquina",
    "thread breakage,rotura de hilo",
    "G-code,código G",
    "CAD/CAM,CAD/CAM",
    "LLM,LLM",
    "LLMs,LLMs",
])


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

    # Crear o actualizar la terminología personalizada en AWS Translate
    translate.import_terminology(
        Name=TERMINOLOGY_NAME,
        MergeStrategy="OVERWRITE",
        TerminologyData={"File": TERMINOLOGIA_CSV.encode("utf-8"), "Format": "CSV"},
    )
    print(f"Terminología '{TERMINOLOGY_NAME}' registrada en AWS Translate.")

    with BD_PATH.open(encoding="utf-8-sig", newline="") as fh:
        r = csv.DictReader(fh)
        cols = r.fieldnames
        rows = list(r)

    pendientes = [
        i for i, row in enumerate(rows)
        if row["Resumen"].strip() and not row["Resumen Traducido (Si corresponde)"].strip()
    ]
    print(f"Total filas: {len(rows)} | Pendientes por traducir: {len(pendientes)}")
    if not pendientes:
        return

    def traducir_uno(idx: int):
        texto = rows[idx]["Resumen"].strip()
        # AWS Translate admite hasta 10,000 bytes por llamada; los abstracts son < 4,000 bytes
        resp = translate.translate_text(
            Text=texto[:9500],
            SourceLanguageCode="en",
            TargetLanguageCode="es",
            TerminologyNames=[TERMINOLOGY_NAME],
        )
        return idx, resp["TranslatedText"]

    traducidos = 0
    errores = 0
    for inicio in range(0, len(pendientes), TAMANO_LOTE):
        lote = pendientes[inicio : inicio + TAMANO_LOTE]
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
            futs = [ex.submit(traducir_uno, idx) for idx in lote]
            for fut in as_completed(futs):
                try:
                    idx, txt = fut.result()
                    rows[idx]["Resumen Traducido (Si corresponde)"] = txt
                    traducidos += 1
                except Exception as e:
                    errores += 1
                    print(f"Error traduciendo fila: {e}")

        # Guardado incremental por lote
        with BD_PATH.open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=cols)
            w.writeheader()
            w.writerows(rows)
        print(f"  Lote {inicio // TAMANO_LOTE + 1}: {traducidos}/{len(pendientes)} traducidos (errores: {errores})")

    print(f"Finalizado: {traducidos} resúmenes traducidos, {errores} errores.")


if __name__ == "__main__":
    main()
