"""Testes de ponta a ponta do Bazar no navegador, um conjunto por hospedagem.

O testes/rodar.py sobe cada hospedagem e chama testar(). Cada verificação corresponde
a uma regra do CONTRIBUTING.md e não depende de itens específicos do catálogo.
"""

import json
import os
from pathlib import Path

from playwright.async_api import async_playwright

RAIZ = Path(__file__).resolve().parents[1]
RESULTADOS = RAIZ / "testes" / "resultados"
CHAVE_PRESETS = "bazar-vestulia-presets-v1"
COM_MAPA = {"pages": True, "servidor": True, "apps-script": False}


class Verificacoes:
    def __init__(self, modo):
        self.modo = modo
        self.itens = []

    def __call__(self, descricao, ok, detalhe=""):
        self.itens.append((descricao, bool(ok)))
        marca = "ok" if ok else "FALHOU"
        print(f"  [{marca}] {descricao}" + (f" ({detalhe})" if detalhe else ""), flush=True)


async def abrir(contexto, url):
    pagina = await contexto.new_page()
    pagina.erros = []
    pagina.on("pageerror", lambda erro: pagina.erros.append(str(erro)))
    await pagina.goto(url)
    await pagina.wait_for_function("document.querySelectorAll('#bazar tbody tr').length > 0", timeout=30000)
    await pagina.wait_for_timeout(300)
    return pagina


async def visiveis(pagina, nome):
    return await pagina.evaluate(
        """nome => [...document.querySelectorAll('#bazar .nm')]
             .filter(elemento => elemento.textContent === nome && elemento.offsetParent !== null).length""",
        nome,
    )


async def aba_selecionada(pagina):
    return await pagina.evaluate("document.querySelector('.districts [aria-selected=true]')?.id")


async def estrutura(navegador, modo, url, checar):
    contexto = await navegador.new_context(viewport={"width": 1280, "height": 900})
    pagina = await abrir(contexto, url)
    abas = await pagina.eval_on_selector_all(".districts [role=tab]", "abas => abas.map(aba => aba.id)")
    esperadas = (["aba-mapa"] if COM_MAPA[modo] else []) + ["aba-bazar", "aba-cidade"]
    checar("abas", abas == esperadas, ", ".join(abas))
    checar("aba inicial", await aba_selecionada(pagina) == esperadas[0], await aba_selecionada(pagina))

    if COM_MAPA[modo]:
        await pagina.click("#aba-mapa")
        await pagina.wait_for_function("document.querySelector('.map-art').naturalWidth > 0", timeout=30000)
        antes = await pagina.inner_text("#map-zoom-level")
        await pagina.click("#map-zoom-in")
        depois = await pagina.inner_text("#map-zoom-level")
        checar("mapa carrega e aceita zoom", antes != depois, f"{antes} → {depois}")
    else:
        vestigio = await pagina.evaluate("Boolean(document.querySelector('#mapa, #aba-mapa, .map-art, #map-view'))")
        checar("nenhum vestígio do mapa na página", not vestigio)

    inicial = "mapa" if COM_MAPA[modo] else "bazar"
    oculto = await abrir(contexto, url.rstrip("/") + "/#emporio")
    checar("#emporio sem descobrir o Empório abre a aba inicial",
           await aba_selecionada(oculto) == f"aba-{inicial}" and oculto.url.endswith(f"#{inicial}"),
           f"{await aba_selecionada(oculto)}, {oculto.url.rsplit('/', 1)[-1]}")
    erros = pagina.erros + oculto.erros
    checar("sem erros de JavaScript", not erros, "; ".join(erros))
    await contexto.close()


async def sem_modo_mestre(navegador, url, checar):
    contexto = await navegador.new_context(viewport={"width": 1280, "height": 900})
    pagina = await abrir(contexto, url)
    await pagina.click("#aba-bazar")
    checar("seletor Jogador/Mestre oculto", not await pagina.is_visible("#papel"))
    checar("barra de presets oculta", not await pagina.is_visible("#presets"))
    checar("botão Entrar como mestre oculto", not await pagina.is_visible("#acesso-mestre"))

    # Um rascunho antigo, salvo quando o navegador ainda mostrava o modo mestre, que esconde um item.
    item = await pagina.evaluate("""() => {
      const nome = [...document.querySelectorAll('#bazar .nm')].find(elemento => elemento.offsetParent !== null);
      return { n: nome.textContent, t: nome.closest('table').dataset.t };
    }""")
    antes = await visiveis(pagina, item["n"])
    chave = json.dumps([item["t"], item["n"]], ensure_ascii=False, separators=(",", ":"))
    rascunho = {"role": "mestre", "active": "antigo", "presets": [{
        "id": "antigo", "name": "Rascunho antigo", "items": [],
        "changes": {chave: {"unavailable": True, "prices": {}}},
    }]}
    await pagina.evaluate("([chave, estado]) => localStorage.setItem(chave, JSON.stringify(estado))",
                          [CHAVE_PRESETS, rascunho])
    de_novo = await abrir(contexto, url)
    await de_novo.click("#aba-bazar")
    depois = await visiveis(de_novo, item["n"])
    checar("rascunho antigo salvo no navegador é ignorado",
           antes >= 1 and depois == antes and not await de_novo.is_visible("#papel")
           and not await de_novo.is_visible("#presets"),
           f"{item['n']}: {antes} → {depois}")
    checar("sem erros de JavaScript com o rascunho antigo", not de_novo.erros, "; ".join(de_novo.erros))
    await contexto.close()


async def fluxo_do_mestre(navegador, modo, url, chave, checar):
    contexto = await navegador.new_context(viewport={"width": 1280, "height": 900})
    pagina = await abrir(contexto, url)
    await pagina.click("#aba-bazar")
    if modo == "servidor":
        checar("seletor Jogador/Mestre visível", await pagina.is_visible("#papel"))
        await pagina.select_option("#papel", "mestre")
    else:
        checar("seletor Jogador/Mestre oculto (o Apps Script usa a chave)", not await pagina.is_visible("#papel"))
        await pagina.click("#acesso-mestre")
        await pagina.fill("#form-mestre [name=chave]", "chave-errada-com-tamanho-valido")
        await pagina.click("#form-mestre [type=submit]")
        await pagina.wait_for_selector("#mestre-status:not([hidden])")
        mensagem = await pagina.inner_text("#mestre-status")
        checar("chave errada recusada", "inválida" in mensagem, mensagem)
        await pagina.fill("#form-mestre [name=chave]", chave)
        await pagina.click("#form-mestre [type=submit]")
        await pagina.wait_for_function("document.getElementById('acesso-mestre').textContent.includes('Sair')")
        checar("entra como mestre com a chave certa", True)

    await pagina.click("#novo-preset")
    await pagina.fill("#form-preset [name=nome]", "Preset de teste")
    await pagina.click("#form-preset [type=submit]")
    editar = pagina.locator("#bazar button[data-edit]").first
    nome = (await editar.get_attribute("aria-label")).removeprefix("Editar ")
    antes = await visiveis(pagina, nome)
    await editar.click()
    await pagina.uncheck("#form-item [name=disponivel]")
    await pagina.click("#form-item [type=submit]")
    await pagina.click("#publicar-preset")
    if modo == "servidor":
        await pagina.fill("#form-publicar [name=chave]", chave)
    await pagina.click("#form-publicar [type=submit]")
    await pagina.wait_for_function(
        "document.getElementById('publicar-preset').textContent.startsWith('Republicar')", timeout=20000)
    checar("mestre publica o preset", True)

    jogadores = await navegador.new_context(viewport={"width": 1280, "height": 900})
    jogador = await abrir(jogadores, url)
    await jogador.click("#aba-bazar")
    await jogador.select_option("#preset-ativo", label="Preset de teste")
    await jogador.wait_for_timeout(300)
    depois = await visiveis(jogador, nome)
    checar("jogador vê o preset publicado sem o item indisponível",
           antes >= 1 and depois == antes - 1, f"{nome}: {antes} → {depois}")
    erros = pagina.erros + jogador.erros
    checar("sem erros de JavaScript no fluxo do mestre", not erros, "; ".join(erros))
    await contexto.close()
    await jogadores.close()


async def testar(modo, url, chave=""):
    """Roda as verificações de uma hospedagem e devolve a lista de (descrição, passou)."""
    checar = Verificacoes(modo)
    executavel = os.environ.get("BAZAR_CHROME") or None
    async with async_playwright() as playwright:
        navegador = await playwright.chromium.launch(executable_path=executavel)
        try:
            await estrutura(navegador, modo, url, checar)
            if modo == "pages":
                await sem_modo_mestre(navegador, url, checar)
            else:
                await fluxo_do_mestre(navegador, modo, url, chave, checar)
        except Exception as erro:
            checar("execução sem erro inesperado", False, f"{type(erro).__name__}: {erro}".splitlines()[0])
            RESULTADOS.mkdir(parents=True, exist_ok=True)
            paginas = [pagina for contexto in navegador.contexts for pagina in contexto.pages]
            for indice, pagina in enumerate(paginas):
                await pagina.screenshot(path=RESULTADOS / f"{modo}-{indice}.png", full_page=True)
        finally:
            await navegador.close()
    return checar.itens
