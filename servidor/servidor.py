"""Serve o Bazar e guarda os presets publicados em SQLite."""

import argparse
import json
import mimetypes
import os
import re
import sqlite3
from contextlib import closing
from hmac import compare_digest
from pathlib import Path
from wsgiref.util import FileWrapper


ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
API = "/api/presets"
MAX_BODY = 256 * 1024
MAX_PRESETS = 100
IDENTIFIER = re.compile(r"[a-z0-9-]{1,80}")
BASE_RECORDS = {
    (record["t"], record["n"]): len(record["c"])
    for record in json.loads((SITE / "itens.json").read_text(encoding="utf-8"))
}
WIDTHS = {table: width for (table, _), width in BASE_RECORDS.items()}


def is_text(value, limit):
    return isinstance(value, str) and len(value) <= limit


def is_id(value):
    return isinstance(value, str) and IDENTIFIER.fullmatch(value) is not None


def valid_item(item):
    if not isinstance(item, dict) or not is_id(item.get("id")):
        return False
    table = item.get("t")
    cells = item.get("c")
    return (
        isinstance(table, str) and isinstance(cells, list) and len(cells) == WIDTHS.get(table)
        and all(is_text(cell, 250) for cell in cells)
        and is_text(item.get("n"), 100) and bool(item["n"].strip())
        and is_text(item.get("g"), 120) and is_text(item.get("d"), 4000)
        and is_text(item.get("price", ""), 250) and type(item.get("unavailable")) is bool
    )


def valid_change(key, change):
    try:
        fields = json.loads(key)
    except ValueError:
        return False
    if not isinstance(fields, list) or len(fields) != 2 or not all(isinstance(field, str) for field in fields):
        return False
    width = BASE_RECORDS.get(tuple(fields))
    if width is None or not isinstance(change, dict) or type(change.get("unavailable")) is not bool:
        return False
    prices = change.get("prices")
    indices = {str(index) for index in range(width)}
    return (
        isinstance(prices, dict) and is_text(change.get("price", ""), 250)
        and all(index in indices and is_text(price, 250) for index, price in prices.items())
    )


def valid_preset(preset):
    if not isinstance(preset, dict) or not is_id(preset.get("id")):
        return False
    name, items, changes = preset.get("name"), preset.get("items"), preset.get("changes")
    return (
        is_text(name, 80) and bool(name.strip())
        and isinstance(items, list) and all(valid_item(item) for item in items)
        and len({item["id"] for item in items}) == len(items)
        and isinstance(changes, dict) and all(valid_change(key, change) for key, change in changes.items())
    )


def json_response(start_response, status, data):
    body = json.dumps(data, separators=(",", ":")).encode()
    start_response(status, [
        ("Content-Type", "application/json"), ("Cache-Control", "no-store"),
        ("Content-Length", str(len(body))), ("X-Content-Type-Options", "nosniff"),
    ])
    return [body]


def serve_static(environ, start_response):
    method = environ["REQUEST_METHOD"]
    if method not in ("GET", "HEAD"):
        start_response("405 Method Not Allowed", [("Allow", "GET, HEAD")])
        return [b""]

    path = environ["PATH_INFO"].lstrip("/") or "index.html"
    if any(part.startswith(".") for part in path.split("/")) or "\x00" in path:
        start_response("404 Not Found", [])
        return [b""]
    file = (SITE / path).resolve()
    if not file.is_relative_to(SITE) or not file.is_file():
        start_response("404 Not Found", [])
        return [b""]

    start_response("200 OK", [
        ("Content-Type", mimetypes.guess_type(file.name)[0] or "application/octet-stream"),
        ("Content-Length", str(file.stat().st_size)), ("Cache-Control", "no-cache"),
        ("X-Content-Type-Options", "nosniff"),
    ])
    return [] if method == "HEAD" else FileWrapper(file.open("rb"))


def create_app(db_path=None, master_key=None):
    db_path = Path(db_path or os.environ.get("VESTULIA_DB") or ROOT / ".vestulia/presets.sqlite3")
    master_key = master_key if master_key is not None else os.environ.get("VESTULIA_MASTER_KEY", "")
    if master_key and not re.fullmatch(r"[A-Za-z0-9_-]{24,256}", master_key):
        raise ValueError("VESTULIA_MASTER_KEY deve ser uma chave URL-safe de 24 a 256 caracteres.")
    authorization = f"Bearer {master_key}".encode()
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(db_path)) as db, db:
        db.execute("CREATE TABLE IF NOT EXISTS presets (id TEXT PRIMARY KEY, payload TEXT NOT NULL)")

    def application(environ, start_response):
        if environ["PATH_INFO"] != API:
            return serve_static(environ, start_response)

        def respond(status, data):
            return json_response(start_response, status, data)

        try:
            method = environ["REQUEST_METHOD"]
            if method == "GET":
                with closing(sqlite3.connect(db_path)) as db:
                    presets = [json.loads(payload) for (payload,) in db.execute("SELECT payload FROM presets")]
                return respond("200 OK", {"publishing": bool(master_key), "presets": presets})
            if method not in ("POST", "DELETE"):
                return respond("405 Method Not Allowed", {"error": "Método indisponível."})
            if not master_key:
                return respond("403 Forbidden", {"error": "A publicação está desativada nesta instalação."})
            if not compare_digest(environ.get("HTTP_AUTHORIZATION", "").encode("latin-1"), authorization):
                return respond("401 Unauthorized", {"error": "A chave do mestre está incorreta."})
            if environ.get("CONTENT_TYPE", "").split(";", 1)[0] != "application/json":
                return respond("415 Unsupported Media Type", {"error": "Envie os dados do preset em JSON."})
            try:
                size = int(environ.get("CONTENT_LENGTH") or 0)
                if not 0 < size <= MAX_BODY:
                    return respond("413 Content Too Large", {"error": "O preset excede o tamanho aceito."})
                payload = json.loads(environ["wsgi.input"].read(size))
                if method == "POST" and not valid_preset(payload):
                    return respond("400 Bad Request", {"error": "O preset contém dados inválidos."})
            except (ValueError, RecursionError):
                return respond("400 Bad Request", {"error": "O preset contém dados inválidos."})

            if method == "DELETE":
                preset_id = payload.get("id") if isinstance(payload, dict) else None
                if not is_id(preset_id):
                    return respond("400 Bad Request", {"error": "O identificador do preset é inválido."})
                with closing(sqlite3.connect(db_path)) as db, db:
                    db.execute("BEGIN IMMEDIATE")
                    previous = db.execute("SELECT payload FROM presets WHERE id = ?", (preset_id,)).fetchone()
                    db.execute("DELETE FROM presets WHERE id = ?", (preset_id,))
                return respond("200 OK", {"id": preset_id, "preset": json.loads(previous[0]) if previous else None})

            preset = payload
            with closing(sqlite3.connect(db_path)) as db, db:
                db.execute("BEGIN IMMEDIATE")
                exists = db.execute("SELECT 1 FROM presets WHERE id = ?", (preset["id"],)).fetchone()
                count = db.execute("SELECT count(*) FROM presets").fetchone()[0]
                if not exists and count >= MAX_PRESETS:
                    return respond("409 Conflict", {"error": "O limite de presets publicados foi atingido."})
                db.execute(
                    "INSERT INTO presets (id, payload) VALUES (?, ?) "
                    "ON CONFLICT(id) DO UPDATE SET payload = excluded.payload",
                    (preset["id"], json.dumps(preset, separators=(",", ":"))),
                )
            return respond("200 OK", {"preset": preset})
        except sqlite3.Error:
            return respond("503 Service Unavailable", {"error": "O armazenamento de presets está indisponível."})

    return application


if __name__ == "__main__":
    from wsgiref.simple_server import make_server

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=int(os.environ.get("PORT", "3000")))
    args = parser.parse_args()
    with make_server(args.host, args.port, create_app()) as server:
        print(f"Bazar de Vestulia em http://{args.host}:{args.port}", flush=True)
        server.serve_forever()
