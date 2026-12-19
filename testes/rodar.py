"""Roda todos os testes do Bazar com um comando só: python3 testes/rodar.py

1. Dados: o build.py passa e o site/itens.json commitado corresponde a dados/.
2. Pacote do Apps Script: o preparar.py gera o pacote sem o mapa e dentro do orçamento.
3. Navegador: GitHub Pages (estático), servidor.py e Apps Script (emulado), cada um com
   as verificações de testes/e2e.py.

Requer Python 3.10+, Node.js 20+ e as dependências de testes/requirements.txt:
    python3 -m pip install -r testes/requirements.txt
    python3 -m playwright install chromium
Para usar um Chrome já instalado, defina BAZAR_CHROME com o caminho do executável.
Em caso de falha, as capturas de tela ficam em testes/resultados/.
"""

import asyncio
import base64
import gzip
import json
import os
import re
import secrets
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request
from contextlib import contextmanager
from pathlib import Path

TESTES = Path(__file__).resolve().parent
RAIZ = TESTES.parent
DIST = RAIZ / "apps_script" / "dist"
ITENS = RAIZ / "site" / "itens.json"
# Orçamento do pacote do Apps Script, em KB do texto base64. Aumentá-lo exige justificativa no PR.
LIMITE_PACOTE_KB = 1500

sys.path.insert(0, str(TESTES))
import e2e  # noqa: E402

resultados = []


def secao(titulo):
    print(f"\n== {titulo}", flush=True)


def checar(descricao, ok, detalhe=""):
    resultados.append((descricao, bool(ok)))
    print(f"  [{'ok' if ok else 'FALHOU'}] {descricao}" + (f" ({detalhe})" if detalhe else ""), flush=True)
    return bool(ok)


def executar(*comando):
    processo = subprocess.run(comando, cwd=RAIZ, capture_output=True, text=True)
    if processo.returncode:
        print(processo.stdout + processo.stderr, flush=True)
    return processo.returncode == 0


def testar_dados(original):
    secao("dados")
    if not checar("build.py conclui sem erros", executar(sys.executable, "build.py")):
        return
    igual = ITENS.read_bytes() == original
    checar("site/itens.json corresponde a dados/", igual,
           "" if igual else "rode python3 build.py e commite o site/itens.json gerado; não o edite à mão")


def testar_pacote():
    """Devolve True se o preparar.py gerou um pacote novo, que pode ir para o navegador."""
    secao("pacote do Apps Script")
    if not checar("preparar.py conclui sem erros", executar(sys.executable, "apps_script/preparar.py")):
        return False
    pacote = (DIST / "Pacote.js").read_text(encoding="utf-8")
    funcoes = re.search(r"const PACOTE = \[(.*?)\];", pacote).group(1).split(",")
    texto = "".join(
        re.search(r'return "(.*)";', (DIST / f"{funcao.strip().removesuffix('_')}.js").read_text(encoding="utf-8"))[1]
        for funcao in funcoes
    )
    conteudo = json.loads(gzip.decompress(base64.b64decode(texto)))
    html, js = conteudo["html"], conteudo["js"]
    checar("nenhum arquivo do mapa no dist", not list(DIST.glob("DadosMapa*.js")))
    checar("HTML do pacote sem a aba e o painel do mapa",
           not any(trecho in html for trecho in ('id="mapa"', 'id="aba-mapa"', "map-art", "mapa:inicio", "mapa:fim")))
    checar("JavaScript do pacote sem o mapa.js", "map-zoom-in" not in js)
    tamanho = len(texto) / 1024
    checar("pacote dentro do orçamento", tamanho <= LIMITE_PACOTE_KB, f"{tamanho:.0f} KB de {LIMITE_PACOTE_KB} KB")
    return True


def porta_livre():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


@contextmanager
def servidor(nome, comando, url, ambiente=None):
    """Sobe um processo, espera a URL responder e o encerra ao sair."""
    log = tempfile.TemporaryFile(mode="w+")
    processo = subprocess.Popen(comando, cwd=RAIZ, stdout=log, stderr=subprocess.STDOUT,
                                env={**os.environ, **(ambiente or {})})
    try:
        limite = time.monotonic() + 30
        while True:
            try:
                with urllib.request.urlopen(url, timeout=2):
                    break
            except OSError:
                if processo.poll() is not None or time.monotonic() > limite:
                    log.seek(0)
                    raise RuntimeError(f"{nome} não respondeu em {url}:\n{log.read()[-2000:]}")
                time.sleep(0.3)
        yield url
    finally:
        processo.terminate()
        try:
            processo.wait(timeout=10)
        except subprocess.TimeoutExpired:
            processo.kill()
        log.close()


def testar_hospedagem(titulo, modo, comando, chave="", ambiente=None):
    secao(titulo)
    porta = porta_livre()
    comando = [parte.format(porta=porta) for parte in comando]
    try:
        with servidor(titulo, comando, f"http://127.0.0.1:{porta}/", ambiente) as url:
            resultados.extend(asyncio.run(e2e.testar(modo, url, chave)))
    except RuntimeError as erro:
        checar("hospedagem sobe e responde", False, str(erro))


def testar_hospedagens(pacote_novo):
    chave = secrets.token_urlsafe(24)
    testar_hospedagem("GitHub Pages (site/ estático, sem backend)", "pages",
                      [sys.executable, "-m", "http.server", "{porta}", "--bind", "127.0.0.1", "--directory", "site"])
    with tempfile.TemporaryDirectory() as pasta:
        ambiente = {"VESTULIA_DB": str(Path(pasta) / "presets.sqlite3"), "VESTULIA_MASTER_KEY": chave}
        testar_hospedagem("servidor Python (servidor/servidor.py)", "servidor",
                          [sys.executable, "servidor/servidor.py", "--port", "{porta}"], chave, ambiente)
    node = shutil.which("node")
    if not pacote_novo or not node:
        secao("Google Apps Script (apps_script/dist emulado)")
        checar("pacote novo e Node.js disponíveis para emular o Apps Script", False,
               "o preparar.py falhou" if not pacote_novo else "instale o Node.js 20+")
        return
    testar_hospedagem("Google Apps Script (apps_script/dist emulado)", "apps-script",
                      [node, str(TESTES / "apps_script_emulador.mjs"), str(DIST), "{porta}", chave, "planilha-de-teste"],
                      chave)


def main():
    original = ITENS.read_bytes()
    try:
        testar_dados(original)
        testar_hospedagens(testar_pacote())
    finally:
        # O build.py e o preparar.py regeneram o itens.json; os testes devolvem a cópia de trabalho como estava.
        ITENS.write_bytes(original)
    falhas = [descricao for descricao, ok in resultados if not ok]
    secao(f"{len(resultados) - len(falhas)}/{len(resultados)} verificações passaram")
    for descricao in falhas:
        print(f"  falhou: {descricao}")
    return 1 if falhas or not resultados else 0


if __name__ == "__main__":
    sys.exit(main())
