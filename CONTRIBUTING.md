# Como contribuir

O Bazar de Vestulia é mantido por Fernando e Enzo, com os mesmos direitos. Este guia vale
para os dois e para qualquer agente de IA que trabalhe no repositório. Os agentes seguem também
o [AGENTS.md](AGENTS.md). A divisão entre o que é comum e o que é de cada peça está na
seção [Arquitetura do README](README.md#arquitetura).

## Regras

1. **A `main` só muda por pull request.** Ninguém envia commits direto para ela nem reescreve
   o histórico dela.
2. **Um PR só entra com o workflow Testes passando.** Não é preciso aprovação de ninguém:
   quem abriu o PR faz o merge.
3. **Tudo em `site/` funciona sem backend.** O GitHub Pages serve a pasta como arquivos
   estáticos. Recursos que dependem de servidor, como os presets, só aparecem quando o
   `site/config.js` traz o link da API do Apps Script ou quando a página encontra a API
   `api/presets` do `servidor.py`.
4. **Cada peça tem sua pasta.** A API de presets do Apps Script fica em `apps_script/`, o
   servidor Python em `servidor/` e o deploy do GitHub Pages, com o link da API, em
   `.github/workflows/pages.yml`. Visual, dados e comportamento comuns ficam em `site/` e `dados/`.
5. **O `site/itens.json` é gerado.** Edite `dados/`, rode `python3 build.py` e commite os dois
   juntos. Nunca edite o `itens.json` à mão.
6. **O Apps Script é só a API de presets.** Ele não serve o site nem guarda arquivos dele: o
   site, com o mapa, sai sempre de `site/`.
7. **Chamadas à API do Apps Script são requisições simples:** GET, ou POST com o corpo em texto
   puro, sem cabeçalhos próprios. O Apps Script não responde à verificação prévia (preflight)
   do CORS, então qualquer outra requisição falha no navegador.
8. **Testes e CI não são afrouxados para um PR passar.** Se um teste falhar, corrija o código.
   Mudar um teste ou um workflow só vale quando esse é o assunto do PR, explicado na descrição.
9. **Segredos ficam fora do repositório:** `.clasp.json`, `.clasprc.json`, a `CHAVE_MESTRE`,
   a `VESTULIA_MASTER_KEY` e o ID da planilha.

Os testes verificam as regras 3, 5, 6 e 7, e a proteção da `main` garante a 1 e a 2.

## Fluxo de trabalho

1. **Combine no GitHub.** Abra uma Issue para o que vai fazer, ou comente numa que já existe,
   para que os dois saibam quem está com o quê. Conversa rápida pode ser no WhatsApp, mas as
   decisões ficam registradas na Issue ou no PR.
2. **Crie uma branch a partir da `main` atualizada.** Uma branch por assunto, de vida curta,
   com o tipo da mudança como prefixo:

   ```bash
   git switch main && git pull --ff-only
   git switch -c feat/descricao-curta
   ```

3. **Faça commits no padrão [Conventional Commits](https://www.conventionalcommits.org/pt-br/v1.0.0/),
   em português:** `tipo(escopo): descrição`, em minúsculas e no presente (`adiciona`,
   `corrige`, `remove`), com o porquê no corpo. Um assunto por commit.
   - Tipos: `feat`, `fix`, `refactor`, `docs`, `test`, `ci`, `chore` e `revert`.
   - Escopos: `site`, `dados`, `apps-script`, `servidor` e `pages`. O escopo diz qual
     hospedagem a mudança afeta. Mudanças só em testes, CI ou documentação dispensam escopo.
4. **Rode os testes** antes de abrir o PR (veja abaixo).
5. **Abra o PR para a `main`** e preencha o template. Com os testes passando, faça o merge com
   **Create a merge commit**, que preserva os commits separados, e apague a branch.

## Testes

```bash
python3 -m pip install -r testes/requirements.txt
python3 -m playwright install chromium
python3 testes/rodar.py
```

O comando exige Python 3.10+ e Node.js 20+ e leva menos de um minuto. Ele verifica os dados, o
projeto do Apps Script e o site num navegador em três situações: estático, como no GitHub Pages
sem presets; com o `servidor.py`; e com a API do Apps Script, como no GitHub Pages com o link
configurado. Para usar um Chrome já instalado no lugar do Chromium do
Playwright, defina `BAZAR_CHROME` com o caminho do executável. Em caso de falha, as capturas de
tela ficam em `testes/resultados/`.

Não acrescente testes a cada mudança. Confira no navegador e conte no PR. Teste novo, só quando
algo puder quebrar sem ninguém notar ou quando a Issue pedir.

No GitHub, o workflow Testes roda o mesmo comando em todo PR e, além disso, constrói e sobe a
imagem Docker do servidor.

A API do Apps Script roda num emulador, o `testes/apps_script_emulador.mjs`, que imita um
aplicativo da Web do Google: `doGet` e `doPost`, o redirecionamento das respostas, o CORS e a
recusa do preflight, com os serviços `ContentService`, `HtmlService`, `Utilities`,
`PropertiesService`, `SpreadsheetApp` e `LockService`. Se o `Bazar.js` passar a usar outro
serviço do Google, estenda o emulador no mesmo PR. Mudanças na API ainda pedem uma conferência
no site real depois do deploy.

## Deploy

| Hospedagem | Quando e como |
|---|---|
| GitHub Pages | Automático, a cada merge na `main`. |
| API do Apps Script | Manual, a partir da `main`, por quem tem acesso ao projeto do Google: o bloco "Enviar o código" do README e depois o `update-deployment`, que mantém o link `/exec`. O link fica no `PRESETS_API_URL` do `pages.yml`. |
| Servidor Python | Manual, com Docker, a partir da `main`, como na seção "Servidor Python" do README. |

Depois de implantar o Apps Script, marque com uma tag o commit que foi ao ar, para os dois
saberem o que está no link `/exec`:

```bash
tag="apps-script-$(date +%Y-%m-%d-%H%M)"
git tag -a "$tag" -m "Apps Script implantado" && git push origin "$tag"
```

`git tag --list 'apps-script-*'` mostra o histórico, e a tag mais recente é a versão no ar.

## Proteção da `main`

Configurada em **Settings → Rules → Rulesets**, igual para todos e sem exceções:

- pull request obrigatório, sem aprovações exigidas;
- status check `testes` obrigatório;
- sem force push e sem apagar a branch.

Se o GitHub Actions estiver fora do ar e algo urgente precisar entrar, a regra pode ser
desativada temporariamente em Settings, o que exige acesso de administrador. Registre o motivo
no PR e reative a regra em seguida.
