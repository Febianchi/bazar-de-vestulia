"""Gera site/itens.json a partir dos módulos de dados e confere o catálogo.

Uso: python3 build.py [--check-pdf]
"""
import html as htmllib
import json
import re
import subprocess
import sys
import unicodedata
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "dados"))
from data5 import T  # noqa: E402  (cada dataN importa e estende o T do anterior)
from culinaria import INGREDIENTES, RECEITAS  # noqa: E402

SITE = HERE / "site"
WIDTH = {"A": 10, "M": 6, "R": 7, "G": 5, "E": 6, "P": 4, "N": 4, "S": 8, "I": 5}
BOOKS = {"LB", "HA", "DA", "AM", "AT", "BE"}


def key(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return s.lower()


def parse_src(src):
    out = []
    for part in src.split("+"):
        m = re.fullmatch(r"(LB|HA|DA|AM|AT|BEb?)(\d+)", part)
        if not m:
            raise ValueError(f"fonte inválida: {src}")
        book, page = m.group(1), int(m.group(2))
        # "BEb" é o brinde no fim do PDF do Bestiário, que recomeça a numeração: BEb2 aparece como B2.
        out.append(["BE", f"B{page}"] if book == "BEb" else [book, page])
    return out


receitas = {
    nome: {"cd": cd, "custo": custo, "ingredientes": ingredientes}
    for nome, _, _, _, _, _, cd, custo, ingredientes in RECEITAS
}
ingredientes_validos = {item[0] for item in INGREDIENTES}
records, problems = [], []
for nome, receita in receitas.items():
    for ingrediente in receita["ingredientes"]:
        if ingrediente not in ingredientes_validos:
            problems.append(f"{nome}: ingrediente fora da tabela: {ingrediente}")
for tkey, kind, sort, groups in T:
    for gname, rows in groups:
        if sort:
            rows = sorted(rows, key=lambda r: key(r[0]))
        for r in rows:
            if len(r) != WIDTH[kind]:
                problems.append(f"{tkey}/{gname}: {r[0]} tem {len(r)} campos (esperado {WIDTH[kind]})")
                continue
            name, src = r[0], r[1]
            n, _, x = name.partition("~")
            if kind == "A":
                cols, tags, desc = list(r[2:8]), [t for t in r[8].split("|") if t], r[9]
            else:
                cols, tags, desc = list(r[2:-1]), [], r[-1]
            for c in cols:
                if not c:
                    problems.append(f"{n}: coluna vazia")
            if kind != "N":  # em "N" (melhorias), a 1ª coluna é o efeito, não um preço
                price = cols[0]
                if price != "—" and not re.fullmatch(r"[+]?T\$ [\d.]+(,\d+)?( por km)?", price):
                    problems.append(f"{n}: preço estranho {price!r}")
            rec = {"t": tkey, "g": gname, "n": n, "s": parse_src(src), "c": cols, "d": desc}
            if tkey == "alimentacao" and n in receitas:
                rec["receita"] = receitas[n]
            if x:
                rec["x"] = x
            if tags:
                rec["k"] = tags
            records.append(rec)

# nomes repetidos dentro da mesma tabela
dups = Counter((r["t"], r["n"]) for r in records)
for (t, n), c in dups.items():
    if c > 1:
        problems.append(f"repetido em {t}: {n}")

SITE.mkdir(exist_ok=True)
with open(SITE / "itens.json", "w", encoding="utf-8") as f:
    f.write("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in records) + "\n]\n")

print(f"{len(records)} registros")
by_t = Counter(r["t"] for r in records)
by_g = Counter((r["t"], r["g"]) for r in records)
for t in dict.fromkeys(r["t"] for r in records):
    print(f"  {t:13s} {by_t[t]:4d}   " + " | ".join(f"{g or '—'}: {c}" for (tt, g), c in by_g.items() if tt == t))
by_b = Counter(s[0] for r in records for s in r["s"])
print("  por livro:", dict(by_b))
print(f"  json: {(SITE / 'itens.json').stat().st_size / 1024:.1f} KB")

# conferência com as tabelas do index.html (data-t / data-g)
html = SITE / "index.html"
if html.exists():
    h = html.read_text(encoding="utf-8")
    tables = {t: htmllib.unescape(g) for t, g in re.findall(r'data-t="([^"]+)"(?: data-g="([^"]*)")?', h)}
    for t in by_t:
        if t not in tables:
            problems.append(f"tabela {t} não existe no index.html")
    for (t, g) in by_g:
        gl = [x for x in tables.get(t, "").split("|") if x]
        if gl and g not in gl:
            problems.append(f"grupo '{g}' de {t} não está no data-g do index.html")
        if not gl and g:
            problems.append(f"tabela {t} sem data-g, mas registro tem grupo '{g}'")

# conferência opcional contra o texto dos PDFs
if "--check-pdf" in sys.argv:
    import os
    up = Path(os.environ.get("PDF_DIR", "pdfs"))
    files = {"LB": "f1754075-T20_-_Livro_B_sico-146-169.pdf",
             "HA": "d3b48bfa-T20_-_Her_is_de_Arton-218-245.pdf",
             "DA": "2134093a-T20_-_Deuses_de_Arton-50-56.pdf",
             "AM": "68933a4d-T20_-_Amea_as_de_Arton-394-405.pdf"}

    def compact(s):
        s = s.replace("–", "-").replace("−", "-").replace(" ", " ")
        return re.sub(r"\s+", "", s).lower()

    text = {}
    for b, fn in files.items():
        out = subprocess.run(["pdftotext", "-layout", str(up / fn), "-"], capture_output=True, text=True).stdout
        raw = subprocess.run(["pdftotext", str(up / fn), "-"], capture_output=True, text=True).stdout
        text[b] = compact(out) + "|" + compact(raw)
    miss = []
    for r in records:
        if r["t"] in ("alquimia", "alimentacao"):
            cols = r["c"][:2]          # preço e espaços (o efeito é resumo nosso)
        elif r["t"] == "municoes":
            cols = r["c"][:2]
        else:
            cols = r["c"]
        probe = compact(r["n"] + "".join(cols))
        if not any(probe in text.get(b, "") for b, _ in r["s"]):
            miss.append(f"{r['s'][0][0]}  {r['n']}  {' | '.join(cols)}")
    print(f"\nsem correspondência literal no PDF: {len(miss)}")
    for m in miss:
        print("  ", m)

if problems:
    print("\nPROBLEMAS:")
    for p in problems:
        print("  -", p)
    sys.exit(1)
print("ok")
