#!/usr/bin/env python3
"""Traduce al inglés (AWS Translate, es -> en) los textos libres de los Additional files 3 y 4.

Ejecutar desde la raíz:  uv run --with boto3 python3 scripts/23_traducir_archivos_adicionales_aws.py
Después:                 uv run --with openpyxl python3 scripts/21_generar_archivos_adicionales.py

- Credenciales desde .env (igual que 07_traducir_resumenes_aws.py).
- Registra/actualiza la terminología 'rsl-bordado-en' (es -> en) para fijar términos técnicos.
- Textos traducidos: justificaciones del cribado por título, notas de recuperación, motivos de exclusión,
  país, objetivos, participantes, técnicas, conclusiones y evidencia P1-P5 de los textos completos.
- Caché reanudable en manuscrito/datos/traducciones_en.json ({texto en español: traducción}); solo se
  traducen los textos que aún no están en la caché. No modifica Plantilla-BD.csv (los originales en
  español se conservan).
"""
import csv
import json
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import boto3

ROOT = Path(__file__).resolve().parent.parent
ENV_PATH = ROOT / ".env"
CACHE = ROOT / "manuscrito" / "datos" / "traducciones_en.json"
TERMINOLOGIA = "rsl-bordado-en"
MAX_WORKERS = 8
GUARDAR_CADA = 100

TERMINOLOGIA_CSV = "\n".join([
    "es,en",
    "archivo DST,DST file",
    "archivos DST,DST files",
    "Tajima,Tajima",
    "bordado computarizado,computerized embroidery",
    "bordado a máquina,machine embroidery",
    "bordadora,embroidery machine",
    "digitalización de bordados,embroidery digitization",
    "generación de puntadas,stitch generation",
    "trayectoria de puntada,stitch path",
    "trayectorias de puntada,stitch paths",
    "puntada satén,satin stitch",
    "rotura de hilo,thread breakage",
    "código G,G-code",
    "tejido de punto,knitting",
    "tejido plano,woven fabric",
    "tejido circular,circular weaving",
    "tejidos biaxiales,biaxial fabrics",
    "tipo de tejido,fabric type",
    "CAD/CAM,CAD/CAM",
    "LLM,LLM",
    "LLMs,LLMs",
    "No aplica,Not applicable",
])

# Corrección posterior determinista: "tejido" (tela) traducido como "tissue" (tejido biológico).
POST_EDICION = {
    "flat tissue": "woven fabric",
    "circular tissue": "circular weaving",
    "biaxial tissues": "biaxial fabrics",
    "tissue type": "fabric type",
}


def post_editar(texto: str) -> str:
    for mal, bien in POST_EDICION.items():
        texto = texto.replace(mal, bien)
    return texto


CAMPOS_BD = [
    "País donde se desarrollo la investigación", "Objetivos",
    "Participantes (Población o sujetos de investigación)", "Técnicas / Instrumentos", "Conclusiones",
    "P1", "P2", "P3", "P4", "P5", "Análisis del resumen",
]


def leer_csv(ruta: Path) -> list[dict]:
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def cargar_env(path: Path) -> dict:
    env = {}
    for linea in path.read_text(encoding="utf-8").splitlines():
        linea = linea.strip()
        if linea and not linea.startswith("#") and "=" in linea:
            k, v = linea.split("=", 1)
            env[k.strip().upper()] = v.strip().strip('"').strip("'")
    return env


def textos_a_traducir() -> set[str]:
    bd = leer_csv(ROOT / "Plantilla-BD.csv")
    titulo = leer_csv(ROOT / "cribado" / "cribado_titulo.csv")
    descarga = leer_csv(ROOT / "cribado" / "estado_descarga_pdfs.csv")
    recuperados = {r["N°"] for r in descarga if r["Estado"].startswith("Descargado")}
    textos = {r["Justificación"] for r in titulo} | {r["Notas"] for r in descarga}
    for r in bd:
        if r["N°"] in recuperados:
            textos |= {r[c] for c in CAMPOS_BD}
    return {t.strip() for t in textos if t.strip()}


def main():
    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    cache = {k: post_editar(v) for k, v in cache.items()}
    CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
    pendientes = sorted(t for t in textos_a_traducir() if t not in cache)
    print(f"En caché: {len(cache)} | Pendientes: {len(pendientes)} "
          f"({sum(len(t) for t in pendientes)} caracteres)")
    if not pendientes:
        return

    env = cargar_env(ENV_PATH)
    translate = boto3.Session(
        aws_access_key_id=env["AWS_ACCESS_KEY_ID"],
        aws_secret_access_key=env["AWS_SECRET_ACCESS_KEY"],
        region_name=env.get("AWS_DEFAULT_REGION", "us-east-1"),
    ).client("translate")
    translate.import_terminology(
        Name=TERMINOLOGIA, MergeStrategy="OVERWRITE",
        TerminologyData={"File": TERMINOLOGIA_CSV.encode("utf-8"), "Format": "CSV"},
    )

    def traducir(texto: str):
        resp = translate.translate_text(Text=texto[:9500], SourceLanguageCode="es",
                                        TargetLanguageCode="en", TerminologyNames=[TERMINOLOGIA])
        return texto, resp["TranslatedText"]

    errores = 0
    for inicio in range(0, len(pendientes), GUARDAR_CADA):
        lote = pendientes[inicio:inicio + GUARDAR_CADA]
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
            for fut in as_completed([ex.submit(traducir, t) for t in lote]):
                try:
                    original, traduccion = fut.result()
                    cache[original] = post_editar(traduccion)
                except Exception as e:  # se reintenta en la siguiente ejecución
                    errores += 1
                    print(f"Error: {e}")
        CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
        print(f"  {min(inicio + GUARDAR_CADA, len(pendientes))}/{len(pendientes)} (errores: {errores})")
    print(f"Caché: {len(cache)} traducciones en {CACHE.relative_to(ROOT)}; errores: {errores}.")


if __name__ == "__main__":
    main()
