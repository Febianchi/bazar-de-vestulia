"""Testes de ponta a ponta do Bazar no navegador, um conjunto por hospedagem.

O testes/rodar.py sobe cada hospedagem e chama testar(). Cada verificação corresponde
a uma regra do CONTRIBUTING.md ou a um comportamento descrito no README e não depende de
itens específicos do catálogo.
"""

import json
import os
import re
import unicodedata
from pathlib import Path

from playwright.async_api import async_playwright

RAIZ = Path(__file__).resolve().parents[1]
RESULTADOS = RAIZ / "testes" / "resultados"
CHAVE_PRESETS = "bazar-vestulia-presets-v1"
LIVROS = ("LB", "HA", "DA", "AM", "AT", "BE")
ALCANCES = ("curto", "medio", "longo")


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


async def estrutura(navegador, url, checar):
    contexto = await navegador.new_context(viewport={"width": 1280, "height": 900})
    pagina = await abrir(contexto, url)
    abas = await pagina.eval_on_selector_all(".districts [role=tab]", "abas => abas.map(aba => aba.id)")
    esperadas = ["aba-mapa", "aba-bazar", "aba-cidade"]
    checar("abas", abas == esperadas, ", ".join(abas))
    checar("o mapa é a aba inicial", await aba_selecionada(pagina) == "aba-mapa", await aba_selecionada(pagina))

    await pagina.wait_for_function("document.querySelector('.map-art').naturalWidth > 0", timeout=30000)
    antes = await pagina.inner_text("#map-zoom-level")
    await pagina.click("#map-zoom-in")
    depois = await pagina.inner_text("#map-zoom-level")
    checar("mapa carrega e aceita zoom", antes != depois, f"{antes} → {depois}")

    oculto = await abrir(contexto, url.rstrip("/") + "/#emporio")
    checar("#emporio sem descobrir o Empório abre a aba inicial",
           await aba_selecionada(oculto) == "aba-mapa" and oculto.url.endswith("#mapa"),
           f"{await aba_selecionada(oculto)}, {oculto.url.rsplit('/', 1)[-1]}")
    erros = pagina.erros + oculto.erros
    checar("sem erros de JavaScript", not erros, "; ".join(erros))
    await contexto.close()


async def joia_do_emporio(navegador, url, checar):
    """A joia abaixo do título do Empório volta para a aba de onde a pessoa veio."""
    contexto = await navegador.new_context(viewport={"width": 1280, "height": 900})
    pagina = await abrir(contexto, url)

    async def clicar_na_joia():
        titulo = await pagina.locator(".wordmark-emporium").bounding_box()
        await pagina.mouse.click(titulo["x"] + titulo["width"] * .5, titulo["y"] + titulo["height"] * .83)

    erradas = []
    for aba in ("aba-mapa", "aba-bazar", "aba-cidade"):
        await pagina.click(f"#{aba}")
        await pagina.click("#entrada-emporio")
        entrou = await pagina.is_visible("#emporio")
        if entrou:
            await clicar_na_joia()
        if not entrou or await aba_selecionada(pagina) != aba:
            erradas.append(f"{aba} → {await aba_selecionada(pagina)}")
    # O Voltar do navegador também leva ao Empório: aqui, a pessoa vem da Cidade, não do Bazar.
    await pagina.click("#aba-bazar")
    await pagina.click("#entrada-emporio")
    await pagina.click("#aba-cidade")
    await pagina.go_back()
    await pagina.wait_for_selector("#emporio:not([hidden])")
    await clicar_na_joia()
    if await aba_selecionada(pagina) != "aba-cidade":
        erradas.append(f"Voltar a partir de aba-cidade → {await aba_selecionada(pagina)}")
    checar("a joia do Empório volta para a aba de onde a pessoa veio", not erradas, ", ".join(erradas))

    await pagina.dblclick("#entrada-emporio")
    checar("um clique duplo no símbolo entra no Empório e fica nele", await pagina.is_visible("#emporio"))
    checar("sem erros de JavaScript ao entrar e sair do Empório", not pagina.erros, "; ".join(pagina.erros))
    await contexto.close()


async def contorno_dos_paineis(navegador, url, checar):
    """O painel de uma aba só ganha contorno quando o foco chega a ele pelo Tab."""
    contexto = await navegador.new_context(viewport={"width": 1280, "height": 900})

    async def contornados(pagina):
        return await pagina.eval_on_selector_all(
            ".panel", "paineis => paineis.filter(p => getComputedStyle(p).outlineStyle !== 'none').map(p => p.id)")

    mapa = await abrir(contexto, url.rstrip("/") + "/#mapa")
    bazar = await abrir(contexto, url.rstrip("/") + "/#bazar")
    com_contorno = await contornados(mapa) + await contornados(bazar)
    checar("abrir o link de uma aba não contorna o painel", not com_contorno, ", ".join(com_contorno))

    await bazar.keyboard.press("Tab")
    await bazar.click("#bazar h2 >> visible=true >> nth=0")
    await bazar.keyboard.press("ArrowDown")
    com_contorno = await contornados(bazar)
    checar("clicar no painel e rolar com o teclado não o contorna", not com_contorno, ", ".join(com_contorno))

    await bazar.keyboard.press("Tab")
    await bazar.keyboard.press("Shift+Tab")
    com_contorno = await contornados(bazar)
    checar("chegar ao painel pelo Tab mostra o contorno", com_contorno == ["bazar"],
           await bazar.evaluate("document.activeElement.id || document.activeElement.className"))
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


async def regras_do_bazar(navegador, url, checar):
    """As regras de moedas, venda e carga abrem a aba Bazar, antes das armas, e a busca não as esconde."""
    contexto = await navegador.new_context(viewport={"width": 1280, "height": 900})
    pagina = await abrir(contexto, url)
    await pagina.wait_for_function("document.querySelectorAll('#bazar tbody tr[data-i]').length > 0")
    await pagina.click("#aba-bazar")
    fora_do_topo = []
    for largura in (360, 768, 1280):
        await pagina.set_viewport_size({"width": largura, "height": 900})
        no_topo = await pagina.evaluate("""() => {
          const bloco = document.querySelector("#regras-do-bazar")?.closest("#bazar > *");
          const armas = document.querySelector("#armas").getBoundingClientRect();
          return Boolean(bloco?.offsetHeight) && bloco.getBoundingClientRect().bottom <= armas.top;
        }""")
        if not no_topo:
            fora_do_topo.append(f"{largura} px")
    checar("as regras do bazar vêm antes das armas em todas as larguras", not fora_do_topo, ", ".join(fora_do_topo))
    await pagina.fill("#q", "nenhuma arma tem este texto")
    await pagina.wait_for_function("document.querySelector('#armas').hidden")
    checar("as regras do bazar continuam à vista numa busca sem armas", await pagina.is_visible("#regras-do-bazar"))
    await contexto.close()


async def filtro_de_livros(navegador, url, checar):
    """Cada livro tem um botão no filtro, e um livro que entra depois no catálogo começa ligado."""
    contexto = await navegador.new_context(viewport={"width": 1280, "height": 900})
    pagina = await abrir(contexto, url)

    async def livros(pagina, seletor):
        return await pagina.eval_on_selector_all(seletor, "botoes => botoes.map(botao => botao.dataset.b)")

    botoes = await livros(pagina, ".bk")
    checar("cada livro tem um botão no filtro", botoes == list(LIVROS), ", ".join(botoes))

    # O que o navegador guardava quando o catálogo tinha só quatro livros, com Ameaças desligado.
    await pagina.evaluate(
        "localStorage.setItem('bazar-vestulia', JSON.stringify({ b: ['LB', 'HA', 'DA'], d: true, o: {} }))")
    antigo = await abrir(contexto, url)
    ligados = await livros(antigo, ".bk[aria-pressed=true]")
    checar("um livro que não havia no filtro salvo começa ligado",
           ligados == [livro for livro in LIVROS if livro != "AM"], ", ".join(ligados))

    await antigo.click("#aba-bazar")
    await antigo.click(f".bk[data-b={LIVROS[-1]}]")
    de_novo = await abrir(contexto, url)
    ligados = await livros(de_novo, ".bk[aria-pressed=true]")
    checar("um livro desligado continua desligado ao recarregar",
           ligados == [livro for livro in LIVROS[:-1] if livro != "AM"], ", ".join(ligados))
    erros = pagina.erros + antigo.erros + de_novo.erros
    checar("sem erros de JavaScript no filtro de livros", not erros, "; ".join(erros))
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


def normalizar(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto) if not unicodedata.combining(c)).lower()


def valor_para_ordenar(tipo, registro, coluna):
    """O valor de uma célula pelas regras do README. None ("—" ou fora da escala) conta como o menor."""
    if tipo == "source":
        return min(LIVROS.index(livro) for livro, _ in registro["s"])
    texto = registro["c"][coluna - 1]
    opcao = texto.split(" · ")[0]
    if tipo == "price":
        numero = re.search(r"\d[\d.]*(?:,\d+)?", texto)
        return float(numero[0].replace(".", "").replace(",", ".")) if numero else None
    if tipo in ("number", "penalty"):
        numero = re.search(r"[+–-]?\d+(?:,\d+)?", texto)
        if not numero:
            return None
        valor = float(numero[0].replace("–", "-").replace(",", "."))
        return abs(valor) if tipo == "penalty" else valor
    if tipo == "damage":
        dado = re.search(r"(\d+)d(\d+)", texto)
        return int(dado[1]) * (int(dado[2]) + 1) / 2 if dado else None
    if tipo == "critical":
        # x2 < 19 < 18 < x3 < 19/x3 < x4 < 18/x4: primeiro o multiplicador, depois a margem.
        margem, multiplicador = re.match(r"\d+", opcao), re.search(r"x(\d+)", opcao)
        if not margem and not multiplicador:
            return None
        return (int(multiplicador[1]) if multiplicador else 2, -(int(margem[0]) if margem else 20))
    if tipo == "range":
        alcance = normalizar(re.split(r" · |/", texto)[0]).strip()
        return ALCANCES.index(alcance) if alcance in ALCANCES else None
    return normalizar(texto) if re.search(r"[^\W\d_]", texto) else None


def desempate(registro):
    """Empates: a ordem dos livros, que é a de LIVROS, e então o nome."""
    nome = f"{registro['n']}~{registro['x']}" if registro.get("x") else registro["n"]
    return valor_para_ordenar("source", registro, 0), normalizar(nome)


def fora_de_ordem(linhas, direcao):
    """O primeiro par fora de ordem num bloco, ou None. Cada linha é (nome, valor, desempate)."""
    def chave(valor):
        return (0,) if valor is None else (1, valor)
    for (nome_a, valor_a, desempate_a), (nome_b, valor_b, desempate_b) in zip(linhas, linhas[1:]):
        a, b = chave(valor_a), chave(valor_b)
        if (a == b and desempate_a > desempate_b) or (a != b and (a > b) == (direcao == 1)):
            return f"{nome_a} antes de {nome_b}"
    return None


async def linhas_da_tabela(pagina, tabela):
    """[bloco, índice no itens.json] de cada item, na ordem em que a tabela os mostra."""
    return await pagina.evaluate("""t => {
      let bloco = "";
      const linhas = [];
      for (const tr of document.querySelector(`table[data-t="${t}"]`).tBodies[0].rows) {
        if (tr.classList.contains("gr")) bloco = tr.textContent;
        else if (tr.dataset.i) linhas.push([bloco, Number(tr.dataset.i)]);
      }
      return linhas;
    }""", tabela)


def por_bloco(linhas):
    blocos = {}
    for bloco, indice in linhas:
        blocos.setdefault(bloco, []).append(indice)
    return blocos


async def ordenacao(navegador, url, checar):
    """Cada coluna ordenável, em todas as tabelas: crescente, decrescente e de volta à ordem original."""
    itens = json.loads((RAIZ / "site" / "itens.json").read_text(encoding="utf-8"))
    contexto = await navegador.new_context(viewport={"width": 1280, "height": 900})
    pagina = await abrir(contexto, url)
    await pagina.wait_for_function("document.querySelectorAll('#bazar tbody tr[data-i]').length > 0")
    await pagina.click("#aba-bazar")
    colunas = await pagina.eval_on_selector_all(
        "table[data-t] th[data-sort]",
        "celulas => celulas.map(th => [th.closest('table').dataset.t, th.cellIndex, th.dataset.sort])")
    fora, sem_voltar, aria_errado = [], [], []
    for tabela, coluna, tipo in colunas:
        original = await linhas_da_tabela(pagina, tabela)
        for direcao, esperado in ((1, "ascending"), (-1, "descending"), (0, None)):
            aria = await pagina.evaluate("""([t, coluna]) => {
              const celulas = document.querySelector(`table[data-t="${t}"]`).tHead.rows[0].cells;
              celulas[coluna].querySelector("button").click();
              return [...celulas].map(celula => celula.getAttribute("aria-sort"));
            }""", [tabela, coluna])
            if aria != [esperado if indice == coluna else None for indice in range(len(aria))]:
                aria_errado.append(f"{tabela}[{coluna}]")
            linhas = await linhas_da_tabela(pagina, tabela)
            if not direcao:
                if linhas != original:
                    sem_voltar.append(f"{tabela}[{coluna}]")
                continue
            blocos = por_bloco(linhas)
            if list(blocos) != list(por_bloco(original)) or any(
                    sorted(blocos[bloco]) != sorted(indices) for bloco, indices in por_bloco(original).items()):
                fora.append(f"{tabela}[{coluna}]: itens trocaram de bloco")
                continue
            for indices in blocos.values():
                problema = fora_de_ordem([(itens[i]["n"], valor_para_ordenar(tipo, itens[i], coluna),
                                           desempate(itens[i])) for i in indices], direcao)
                if problema:
                    fora.append(f"{tabela}[{coluna}] {'crescente' if direcao == 1 else 'decrescente'}: {problema}")
    checar("cada coluna ordena os itens dentro dos blocos, com empates por livro e nome",
           colunas and not fora, "; ".join(fora[:3]) or f"{len(colunas)} colunas")
    checar("o terceiro clique volta à ordem original", colunas and not sem_voltar, ", ".join(sem_voltar[:5]))
    checar("aria-sort acompanha a coluna e a direção", colunas and not aria_errado, ", ".join(aria_errado[:5]))

    botao = pagina.locator("#bazar th[data-sort] button").first
    await botao.click()
    await botao.click()
    tabela = await botao.evaluate("botao => botao.closest('table').dataset.t")
    antes = await linhas_da_tabela(pagina, tabela)
    de_novo = await abrir(contexto, url)
    await de_novo.wait_for_function("document.querySelectorAll('#bazar tbody tr[data-i]').length > 0")
    depois = await linhas_da_tabela(de_novo, tabela)
    aria = await de_novo.evaluate(
        "t => document.querySelector(`table[data-t='${t}'] th[aria-sort]`)?.getAttribute('aria-sort')", tabela)
    checar("a ordem escolhida continua depois de recarregar", antes == depois and aria == "descending",
           f"{tabela}: {aria}")
    erros = pagina.erros + de_novo.erros
    checar("sem erros de JavaScript ao ordenar", not erros, "; ".join(erros))
    await contexto.close()


async def tabelas_na_tela(pagina, largura):
    """[tabela, se há texto cortado à direita, se o aviso aparece, a máscara da borda] das tabelas à vista."""
    await pagina.wait_for_timeout(300)
    return await pagina.evaluate("""largura => [...document.querySelectorAll(".scroll")]
      .filter(caixa => caixa.offsetParent)
      .map(caixa => {
        const borda = Math.min(largura, caixa.getBoundingClientRect().right);
        const conteudo = document.createRange();
        const cortada = [...caixa.querySelectorAll("th, td")].some(celula => {
          if (!celula.offsetParent) return false;
          conteudo.selectNodeContents(celula);
          return conteudo.getBoundingClientRect().right > borda + 1;
        });
        return [caixa.querySelector("table").dataset.t, cortada,
                getComputedStyle(caixa, "::before").content !== "none", getComputedStyle(caixa).maskImage];
      })""", largura)


async def celular(navegador, url, checar):
    """Numa tela de 360 px, cada tabela mostra todas as colunas ou avisa que continua para o lado."""
    largura = 360
    contexto = await navegador.new_context(viewport={"width": largura, "height": 800},
                                           is_mobile=True, has_touch=True)
    # O Chromium não repassa ao Playwright os erros do ResizeObserver, só ao evento error da página.
    await contexto.add_init_script(
        "window.errosDaJanela = []; addEventListener('error', evento => errosDaJanela.push(evento.message))")
    pagina = await abrir(contexto, url)
    await pagina.wait_for_function("document.querySelectorAll('#bazar tbody tr[data-i]').length > 0")
    tabelas, paginas_largas = [], []
    for aba in ("#aba-cidade", "#entrada-emporio", "#aba-bazar"):
        await pagina.click(aba)
        tabelas += await tabelas_na_tela(pagina, largura)
        if await pagina.evaluate("document.documentElement.scrollWidth") > largura:
            paginas_largas.append(aba)
    erradas = [tabela for tabela, cortada, aviso, mascara in tabelas if not cortada == aviso == (mascara != "none")]
    com_aviso = [tabela for tabela, _, aviso, _ in tabelas if aviso]
    checar(f"a {largura} px, cada tabela mostra todas as colunas ou avisa que continua para o lado",
           tabelas and not erradas,
           ", ".join(erradas) or f"{len(tabelas)} tabelas, com aviso: {', '.join(com_aviso) or 'nenhuma'}")
    checar(f"a {largura} px, a página não rola para o lado", not paginas_largas, ", ".join(paginas_largas))

    # Um texto mais largo que a tela, como um preset pode ter, na primeira tabela da aba Bazar.
    caixa = pagina.locator("#bazar .scroll").first
    await caixa.evaluate("""caixa => {
      caixa.querySelector("tr[data-i]").cells[1].textContent = "9".repeat(80);
      caixa.scrollLeft = 0;
    }""")
    _, cortada, aviso, no_inicio = (await tabelas_na_tela(pagina, largura))[0]
    await caixa.evaluate("caixa => { caixa.scrollLeft = caixa.scrollWidth; }")
    _, cortada_no_fim, aviso_no_fim, no_fim = (await tabelas_na_tela(pagina, largura))[0]
    checar("uma tabela mais larga que a tela avisa e esmaece do lado em que continua",
           cortada and not cortada_no_fim and aviso and aviso_no_fim
           and "none" not in (no_inicio, no_fim) and no_inicio != no_fim,
           f"início: {no_inicio.split(',')[0]}, fim: {no_fim.split(',')[0]}")
    erros = pagina.erros + await pagina.evaluate("errosDaJanela")
    checar("sem erros de JavaScript no celular", not erros, "; ".join(erros))
    await contexto.close()


async def testar(modo, url, chave=""):
    """Roda as verificações de uma hospedagem e devolve a lista de (descrição, passou)."""
    checar = Verificacoes(modo)
    executavel = os.environ.get("BAZAR_CHROME") or None
    async with async_playwright() as playwright:
        navegador = await playwright.chromium.launch(executable_path=executavel)
        try:
            await estrutura(navegador, url, checar)
            if modo == "pages":
                await joia_do_emporio(navegador, url, checar)
                await contorno_dos_paineis(navegador, url, checar)
                await sem_modo_mestre(navegador, url, checar)
                await regras_do_bazar(navegador, url, checar)
                await filtro_de_livros(navegador, url, checar)
                await ordenacao(navegador, url, checar)
                await celular(navegador, url, checar)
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
