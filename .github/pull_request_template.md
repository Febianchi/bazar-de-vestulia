## O que muda

<!-- Uma ou duas frases. Se houver Issue, escreva "Resolve #123". -->

## Por quê

## Hospedagens afetadas

- [ ] Todas (`site/` ou `dados/`)
- [ ] API do Apps Script (`apps_script/` ou `site/apps-script.js`)
- [ ] Servidor Python (`servidor/`)
- [ ] GitHub Pages (`.github/workflows/pages.yml`)
- [ ] Nenhuma: só testes, CI ou documentação

## Checklist

- [ ] `site/` continua funcionando sem backend
- [ ] Se mexi em `dados/`, rodei `python3 build.py` e commitei o `site/itens.json`
- [ ] Se mexi na API do Apps Script, as chamadas continuam simples, sem preflight
- [ ] Rodei `python3 testes/rodar.py`, ou expliquei abaixo o que não rodei
- [ ] Se mudei testes ou um workflow, expliquei o motivo
- [ ] Se afeta a API do Apps Script, vou conferir no site real depois do deploy
- [ ] Atualizei o README ou o CONTRIBUTING.md se o comportamento ou o fluxo mudou

## Como testei

## Feito com agente de IA?

- [ ] Não
- [ ] Sim. Agente: <!-- nome --> · O que uma pessoa conferiu: <!-- o quê -->
