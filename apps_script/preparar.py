"""Prepara a API de presets do Apps Script para publicar pelo clasp.

Copia o Bazar.js e o appsscript.json para apps_script/dist/ e gera o Catalogo.js com o que a
API usa para validar os presets: os itens do catálogo, as colunas de cada tabela e os grupos
de cada categoria. O site não vai para o Apps Script: quem o serve, com o mapa, é o GitHub Pages.
"""

import json
import re
import shutil
import subprocess
import sys
from html import unescape
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SITE = ROOT / "site"
DIST = HERE / "dist"
# O que o preparar.py gera hoje ou gerava quando o Apps Script servia o site inteiro. Como o
# `clasp push --force` envia tudo o que está em dist/, sobras antigas são apagadas. O
# .clasp.json, que não é gerado aqui, fica.
GERADOS = ("Bazar.js", "appsscript.json", "Catalogo.js", "Acesso.html", "Pacote.js", "DadosCatalogo*.js", "DadosMapa*.js")


def json_text(content):
    return json.dumps(content, ensure_ascii=False, separators=(",", ":"))


def catalog_metadata():
    index = (SITE / "index.html").read_text(encoding="utf-8")
    items = json.loads((SITE / "itens.json").read_text(encoding="utf-8"))
    record_widths = {json_text([item["t"], item["n"]]): len(item["c"]) for item in items}
    table_widths = {item["t"]: len(item["c"]) for item in items}
    groups = re.findall(r'data-t="([^"]+)"(?: data-g="([^"]*)")?', index)
    table_groups = {table: unescape(group).split("|") for table, group in groups}
    return (
        "// Gerado pelo apps_script/preparar.py a partir de site/itens.json e site/index.html.\n"
        f"const REGISTROS = {json_text(record_widths)};\n"
        f"const LARGURAS = {json_text(table_widths)};\n"
        f"const GRUPOS = {json_text(table_groups)};\n"
    )


def prepare():
    subprocess.run([sys.executable, str(ROOT / "build.py")], cwd=ROOT, check=True)
    DIST.mkdir(exist_ok=True)
    for pattern in GERADOS:
        for previous in DIST.glob(pattern):
            previous.unlink()
    for name in ("Bazar.js", "appsscript.json"):
        shutil.copyfile(HERE / name, DIST / name)
    (DIST / "Catalogo.js").write_text(catalog_metadata(), encoding="utf-8")
    print(f"API de presets do Apps Script preparada em {DIST.relative_to(ROOT)}.")


if __name__ == "__main__":
    prepare()
