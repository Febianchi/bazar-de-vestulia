# Instruções para agentes de IA

Este arquivo vale para qualquer agente de IA que trabalhe neste repositório. O Claude Code o
carrega pelo `CLAUDE.md`. As regras completas estão no [CONTRIBUTING.md](CONTRIBUTING.md):
leia-o antes de mudar qualquer coisa. Se este arquivo e o CONTRIBUTING.md divergirem, vale o
CONTRIBUTING.md, e diga isso no PR.

## Contexto

O Bazar de Vestulia é um catálogo de Tormenta20 mantido por Fernando (`Febianchi`) e Enzo
(`Boaweit13`), com os mesmos direitos. O site, em `site/`, é o mesmo em todo lugar:

- GitHub Pages: serve o site, com o mapa; tem presets quando o `PRESETS_API_URL` do
  `.github/workflows/pages.yml` aponta para a API do Apps Script;
- Google Apps Script (`apps_script/`): só a API de presets do GitHub Pages, com os presets
  numa planilha do Google;
- servidor Python (`servidor/`): serve o site e guarda os presets em SQLite.

Você trabalha para a pessoa que te chamou, mas o repositório é dos dois. Não desfaça decisões
do outro mantenedor sem que a pessoa peça, e explique o motivo no PR.

## Nunca

- Commitar ou enviar direto para a `main`, reescrever o histórico dela ou apagar branches e tags
  que você não criou. Force push só na sua própria branch, com `--force-with-lease`.
- Fazer o merge de um PR por conta própria. O merge é decisão de uma pessoa.
- Editar `site/itens.json` à mão.
- Fazer algo em `site/` depender de backend.
- Fazer o Apps Script servir o site ou guardar arquivos dele.
- Mandar à API do Apps Script uma requisição que exija preflight: cabeçalho próprio, corpo
  com `Content-Type` de JSON ou método diferente de GET e POST.
- Apagar, pular ou afrouxar testes ou um workflow para um PR passar.
- Acrescentar testes a cada mudança. Confira no navegador e conte no PR. Teste novo, só quando
  algo puder quebrar sem ninguém notar ou quando a Issue pedir.
- Mudar este arquivo, o `CONTRIBUTING.md` ou o `CLAUDE.md` sem pedido explícito.
- Mover código entre `site/`, `dados/`, `apps_script/` e `servidor/`, ou reorganizar pastas,
  sem pedido explícito.
- Commitar segredos: `.clasp.json`, `.clasprc.json`, a `CHAVE_MESTRE`, a `VESTULIA_MASTER_KEY`,
  IDs de planilha ou qualquer outra chave.

Só com pedido explícito da pessoa: implantar o Apps Script ou o servidor, criar as tags de
deploy e mudar configurações do repositório no GitHub (rulesets, Pages, segredos, colaboradores).

## Sempre

1. Comece da `main` atualizada, numa branch nova com o tipo da mudança como prefixo:
   `git fetch origin && git switch -c feat/descricao-curta origin/main`.
2. Ponha visual, dados e comportamento comuns em `site/` ou `dados/`, funcionando no GitHub
   Pages, com e sem a API do Apps Script, e no servidor Python. O que é só de uma peça vai
   na pasta dela.
3. Ao mudar `dados/`, rode `python3 build.py` e commite o `site/itens.json` gerado junto.
4. Faça commits em Conventional Commits, em português, um assunto por commit, com o porquê no
   corpo. Os tipos e escopos estão no CONTRIBUTING.md.
5. Rode `python3 testes/rodar.py` antes de abrir o PR e só o abra com tudo passando. Se não
   puder rodar alguma parte, diga no PR qual e por quê.
6. Se o `apps_script/Bazar.js` passar a usar outro serviço do Google, estenda o
   `testes/apps_script_emulador.mjs` no mesmo PR.
7. Atualize o README ou o CONTRIBUTING.md quando o comportamento ou o fluxo mudar.
8. Abra o PR para a `main` com o template preenchido, inclusive a seção "Feito com agente de
   IA?", e diga o que foi testado e o que não foi.

## Comandos

```bash
python3 build.py                   # regenera site/itens.json a partir de dados/
python3 apps_script/preparar.py    # gera a API do Apps Script em apps_script/dist/
python3 -m pip install -r testes/requirements.txt && python3 -m playwright install chromium
python3 testes/rodar.py            # todos os testes; exige Python 3.10+ e Node.js 20+
cd site && python3 -m http.server  # o site como no GitHub Pages, em http://localhost:8000
```
