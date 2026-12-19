"""Roda todos os testes do Bazar com um comando só: python3 testes/rodar.py

1. Dados: o build.py passa e o site/itens.json commitado corresponde a dados/.
2. Apps Script: o preparar.py gera um projeto só com a API de presets, sem o site.
3. Navegador, com as verificações de testes/e2e.py: o site estático, como no GitHub Pages sem
   presets; o servidor.py; e o site com a API do Apps Script (emulada), como no GitHub Pages
   com o link da API configurado. Nesse último, nenhuma chamada pode precisar de preflight e o
   link /exec antigo precisa levar ao site.

Requer Python 3.10+, Node.js 20+ e as dependências de testes/requirements.txt:
    python3 -m pip install -r testes/requirements.txt
    python3 -m playwright install chromium
Para usar um Chrome já instalado, defina BAZAR_CHROME com o caminho do executável.
Em caso de falha, as capturas de tela ficam em testes/resultados/.
"""

import asyncio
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
# O Apps Script é só a API de presets: o projeto não leva o site nem os arquivos dele.
ARQUIVOS_DA_API = {"Bazar.js", "Catalogo.js", "appsscript.json"}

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


def testar_apps_script():
    """Devolve True se o preparar.py gerou o projeto do Apps Script, que pode ir para o emulador."""
    secao("Apps Script (apps_script/dist)")
    if not checar("preparar.py conclui sem erros", executar(sys.executable, "apps_script/preparar.py")):
        return False
    arquivos = {arquivo.name for arquivo in DIST.iterdir() if not arquivo.name.startswith(".")}
    checar("o projeto do Apps Script tem só a API de presets", arquivos == ARQUIVOS_DA_API,
           ", ".join(sorted(arquivos ^ ARQUIVOS_DA_API)))
    return True


def portas_livres(quantidade):
    soquetes = [socket.socket() for _ in range(quantidade)]
    try:
        for sock in soquetes:
            sock.bind(("127.0.0.1", 0))
        return [sock.getsockname()[1] for sock in soquetes]
    finally:
        for sock in soquetes:
            sock.close()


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
    [porta] = portas_livres(1)
    comando = [parte.format(porta=porta) for parte in comando]
    try:
        with servidor(titulo, comando, f"http://127.0.0.1:{porta}/", ambiente) as url:
            resultados.extend(asyncio.run(e2e.testar(modo, url, chave)))
    except RuntimeError as erro:
        checar("hospedagem sobe e responde", False, str(erro))


def testar_pages_com_apps_script(projeto_novo, chave):
    secao("GitHub Pages com a API do Apps Script (apps_script/dist emulado)")
    node = shutil.which("node")
    if not projeto_novo or not node:
        checar("projeto do Apps Script e Node.js disponíveis para emular a API", False,
               "o preparar.py falhou" if not projeto_novo else "instale o Node.js 20+")
        return
    porta_api, porta_site = portas_livres(2)
    api = f"http://127.0.0.1:{porta_api}/exec"
    emulador = [node, str(TESTES / "apps_script_emulador.mjs"), str(DIST), str(porta_api), chave, "planilha-de-teste"]
    try:
        with tempfile.TemporaryDirectory() as pasta, servidor("emulador do Apps Script", emulador, api):
            # O site como o workflow do GitHub Pages o publica, com o config.js apontando para a API.
            site = Path(pasta) / "site"
            shutil.copytree(RAIZ / "site", site)
            (site / "config.js").write_text(
                f"globalThis.vestuliaConfig = {json.dumps({'presetsApi': api})};\n", encoding="utf-8")
            comando = [sys.executable, "-m", "http.server", str(porta_site), "--bind", "127.0.0.1",
                       "--directory", str(site)]
            with servidor("site com a API configurada", comando, f"http://127.0.0.1:{porta_site}/") as url:
                resultados.extend(asyncio.run(e2e.testar("apps-script", url, chave)))
            with urllib.request.urlopen(api.replace("/exec", "/__preflights"), timeout=10) as resposta:
                recusados = json.load(resposta)["recusados"]
            checar("nenhuma chamada do site precisou de preflight", recusados == 0, f"{recusados} recusada(s)")
            endereco = re.search(r'^const SITE = "([^"]+)";', (DIST / "Bazar.js").read_text(encoding="utf-8"), re.M)[1]
            with urllib.request.urlopen(api, timeout=10) as resposta:
                pagina = resposta.read().decode("utf-8")
            checar("o link /exec antigo leva ao site", f'href="{endereco}"' in pagina, endereco)
    except RuntimeError as erro:
        checar("hospedagem sobe e responde", False, str(erro))


def testar_hospedagens(projeto_novo):
    chave = secrets.token_urlsafe(24)
    testar_hospedagem("GitHub Pages (site/ estático, sem presets)", "pages",
                      [sys.executable, "-m", "http.server", "{porta}", "--bind", "127.0.0.1", "--directory", "site"])
    with tempfile.TemporaryDirectory() as pasta:
        ambiente = {"VESTULIA_DB": str(Path(pasta) / "presets.sqlite3"), "VESTULIA_MASTER_KEY": chave}
        testar_hospedagem("servidor Python (servidor/servidor.py)", "servidor",
                          [sys.executable, "servidor/servidor.py", "--port", "{porta}"], chave, ambiente)
    testar_pages_com_apps_script(projeto_novo, chave)


def main():
    original = ITENS.read_bytes()
    try:
        testar_dados(original)
        testar_hospedagens(testar_apps_script())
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
