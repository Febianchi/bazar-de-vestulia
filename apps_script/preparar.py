"""Empacota o site e seus recursos para publicar pelo clasp.

O pacote fica sem a aba do mapa: a imagem tem cerca de 2,4 MB e pesaria demais no
Apps Script. No GitHub Pages o mapa continua disponível como arquivo estático.
"""

import base64
import gzip
import json
import mimetypes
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
SOURCE_CHUNK = 140_000
MAP_BLOCK = re.compile(r"[ \t]*<!-- mapa:inicio -->\n.*?<!-- mapa:fim -->\n", re.S)
MAP_MARKER = re.compile(r"<!-- mapa:(inicio|fim) -->")


def read(name):
    return (SITE / name).read_text(encoding="utf-8")


def data_url(name):
    asset = SITE / name
    mime = mimetypes.guess_type(str(asset))[0]
    return f"data:{mime};base64," + b64(asset.read_bytes())


def b64(content):
    return base64.b64encode(content).decode("ascii")


def json_text(content):
    return json.dumps(content, ensure_ascii=False, separators=(",", ":"))


def chunks(content, size):
    return [content[index:index + size] for index in range(0, len(content), size)]


def without_map(body):
    """Remove os trechos de site/index.html entre <!-- mapa:inicio --> e <!-- mapa:fim -->."""
    markers = MAP_MARKER.findall(body)
    if markers != ["inicio", "fim"] * (len(markers) // 2):
        raise SystemExit("site/index.html: cada <!-- mapa:inicio --> precisa do seu <!-- mapa:fim --> "
                         "antes do próximo trecho do mapa.")
    body = MAP_BLOCK.sub("", body)
    if any(marker in body for marker in ("mapa:inicio", "mapa:fim", 'id="mapa"', 'aria-controls="mapa"')):
        raise SystemExit("site/index.html: a aba e o painel do mapa precisam ficar entre "
                         "<!-- mapa:inicio --> e <!-- mapa:fim -->, cada um em sua própria linha.")
    return body


def inline_assets(body):
    symbols = []
    for name in ("entrelacos", "separadores"):
        svg = read(f"assets/{name}.svg")
        svg = svg.replace("<svg ", '<svg aria-hidden="true" width="0" height="0" style="position:absolute" ')
        svg = re.sub(r'\b(id="|href="#)([\w-]+)"', rf'\g<1>{name}-\2"', svg)
        body = body.replace(f'href="assets/{name}.svg#', f'href="#{name}-')
        symbols.append(svg)
    body = re.sub(r'src="(assets/[^"\n]+)"', lambda match: 'src="' + data_url(match[1]) + '"', body)
    return "\n".join([*symbols, body])


def write_catalog_functions(catalog):
    functions = []
    for index, fragment in enumerate(chunks(catalog, SOURCE_CHUNK)):
        name = f"DadosCatalogo{index}"
        function = f"{name}_"
        (DIST / f"{name}.js").write_text(f'function {function}() {{ return "{fragment}"; }}\n', encoding="utf-8")
        functions.append(function)
    return "[" + ",".join(functions) + "]"


def prepare():
    subprocess.run([sys.executable, str(ROOT / "build.py")], cwd=ROOT, check=True)
    DIST.mkdir(exist_ok=True)
    for pattern in ("DadosCatalogo*.js", "DadosMapa*.js"):
        for previous in DIST.glob(pattern):
            previous.unlink()
    for name in ("Acesso.html", "Bazar.js", "appsscript.json"):
        shutil.copyfile(HERE / name, DIST / name)

    index = read("index.html")
    html = index.split("<body>", 1)[1].split('<script src="presets.js">', 1)[0]
    theme = re.search(r"<script>(.*?)</script>", index, flags=re.S)[1]
    css = re.sub(r'url\("(assets/[^"\n]+)"\)', lambda match: 'url("' + data_url(match[1]) + '")', read("catalogo.css"))
    items = json.loads(read("itens.json"))
    bundle = {
        "html": inline_assets(without_map(html)),
        "css": css,
        "js": "\n;\n".join([theme, *map(read, ("presets.js", "catalogo.js"))]),
        "items": items,
    }
    record_widths = {json_text([item["t"], item["n"]]): len(item["c"]) for item in items}
    table_widths = {item["t"]: len(item["c"]) for item in items}
    groups = re.findall(r'data-t="([^"]+)"(?: data-g="([^"]*)")?', index)
    table_groups = {table: unescape(group).split("|") for table, group in groups}
    catalog = b64(gzip.compress(json_text(bundle).encode("utf-8"), mtime=0))
    core_functions = write_catalog_functions(catalog)
    (DIST / "Pacote.js").write_text(
        f"const REGISTROS = {json_text(record_widths)};\n"
        f"const LARGURAS = {json_text(table_widths)};\n"
        f"const GRUPOS = {json_text(table_groups)};\n"
        f"const PACOTE = {core_functions};\n",
        encoding="utf-8",
    )
    print(f"Pacote do Apps Script preparado em {DIST.relative_to(ROOT)}.")


if __name__ == "__main__":
    prepare()
