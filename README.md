# Bazar de Vestulia

Catálogo de **Tormenta20** com referências ao Livro Básico, Heróis de Arton,
Deuses de Arton, Ameaças de Arton, Atlas de Arton e Bestiário de Arton.

- **Mapa** abre o site com um mapa regional de Vestulia e controles de zoom na própria aba.
- **Bazar** começa pelas regras de moedas, venda e carga e reúne equipamentos, alquimia, esotéricos, poções e pergaminhos, vestuário, alimentação, animais e veículos.
- **Cidade** reúne estalagens, estábulos, serviços de magia, melhorias e materiais especiais.
- **Empório do Ithelos** reúne itens mágicos específicos, modificações corporais, encantos e maldições. A entrada fica no símbolo dourado abaixo do título, e a joia vermelha, no mesmo lugar, volta para a aba de onde você veio.

Em **Bazar → Alimentação**, as receitas de culinária avançada de *Heróis de Arton*
(pp. 305–309) incluem CD, ingredientes e custo de preparo. O preço da tabela corresponde
à compra de uma porção pronta.

Os botões com os nomes dos livros filtram as tabelas, e o navegador guarda a escolha. Um livro
que entra depois no catálogo começa ligado.

Passe o mouse, toque ou use o teclado para focar o nome de uma entrada e consultar sua descrição.
Ao navegar com o Tab, um contorno mostra onde está o foco, inclusive no painel de cada aba.

No celular, as tabelas vão de borda a borda e cabem inteiras em telas a partir de 360 px de
largura. Se uma não couber, como numa tela menor ou num preset com preços longos, um aviso
aparece acima dela e a borda esmaece do lado em que ela continua.

Clique no cabeçalho de uma coluna para ordenar a tabela por ela. O primeiro clique ordena
do menor para o maior, o segundo inverte e o terceiro volta à ordem original. Os itens só
trocam de lugar dentro do seu bloco: em Armas Mágicas, por exemplo, os Itens Menores
continuam antes dos Médios e dos Maiores. O navegador guarda a ordem escolhida.

- **Empates** seguem a ordem dos livros (Básico, Heróis, Deuses, Ameaças, Atlas, Bestiário) e, no mesmo livro, o nome.
- **Sem valor (—)** conta como o menor: vem primeiro na ordem crescente e por último na decrescente.
- **Dano** usa a primeira notação (`1d8/1d10` conta como `1d8`), comparada pela média.
- **Crítico** vale primeiro pelo multiplicador e depois pela margem:
  `x2`, `19`, `18`, `x3`, `19/x3`, `x4`, `18/x4`.
- **Alcance** vai de curto a longo; *Especial* (um cone de 6 m) vem antes de curto.
- **Penalidade de armadura** vai da menor para a maior: `0`, `–1`, `–2`…
- **Tipo** e **Usada em** seguem a ordem alfabética, e **Fonte** a ordem dos livros.
- Colunas de efeito não ordenam.

## Presets

Os presets aparecem quando o site tem onde guardá-los: no GitHub Pages, pela API do Apps Script
configurada no deploy, ou no `servidor.py`. Sem nenhuma das duas, o site é só o catálogo, sem o
modo mestre.

Entre como **Mestre** para criar um preset. Em um preset ativo,
use **Editar** na linha do item para definir disponibilidade e preço, ou **Adicionar item**
para incluir uma entrada própria. No modo **Jogador**, o catálogo exibe os preços do preset
selecionado e apenas os itens disponíveis. **Catálogo original** abre a lista sem os ajustes.

Os rascunhos e a seleção ficam no navegador. Com o servidor de presets configurado,
selecione um rascunho no modo **Mestre** e use **Publicar para a mesa**. Depois de
editar o rascunho, use **Republicar para a mesa** para atualizar a mesma versão
compartilhada. Ao recarregar o site, os jogadores encontram os presets em **Publicados
para a mesa** no seletor **Preset**.

A confirmação de publicação lista as diferenças em relação ao catálogo original.
Com um preset publicado selecionado, abra a mesma comparação em **Ver diferenças**.
O mestre pode despublicar um preset para retirá-lo da lista da mesa e continuar a editá-lo
como rascunho. Rascunhos inéditos ou despublicados podem ser renomeados ou excluídos
com confirmação. Os controles ficam nas abas de catálogo.

## Como o projeto funciona

```
dados/data1.py   armas, munições, armaduras e escudos, itens gerais
dados/data2.py   alquimia, esotéricos, vestuário, alimentação, animais e veículos, serviços
dados/culinaria.py  pratos, receitas e ingredientes da culinária avançada
dados/data3.py   itens superiores: melhorias e materiais especiais
dados/data4.py   poções e pergaminhos; itens mágicos específicos; modificações corporais
dados/data5.py   encantos e maldições (armas, armaduras, esotéricos, acessórios)
build.py         gera site/itens.json a partir dos dados e confere erros
site/index.html  mapa, abas, categorias e tabelas do catálogo
site/catalogo.css  visual e layout responsivo
site/catalogo.js   abas, busca, filtros, ordenação e pop-ups
site/mapa.js       zoom e arraste do mapa regional
site/presets.js    presets do mestre, ativos só com uma API de presets
site/apps-script.js  cliente da API de presets do Apps Script
site/config.js     link da API do Apps Script; o deploy do GitHub Pages o preenche
site/itens.json  gerado pelo build.py — não edite à mão

apps_script/     API de presets no Google Apps Script, com os presets numa planilha do Google
servidor/        hospedagem com servidor Python e SQLite, também em Docker
testes/          testes do site, do servidor e da API do Apps Script: python3 testes/rodar.py
.github/workflows/pages.yml  publicação no GitHub Pages
```

Os itens moram em `dados/`. Cada linha é uma tupla. Um exemplo de arma:

```python
("Cimitarra", "LB147", "T$ 15", "1d6", "18", "—", "Corte", "1", "Ágil",
 "Espada de lâmina curva e gume muito afiado."),
```

- **Fonte:** `LB` Livro Básico, `HA` Heróis de Arton, `DA` Deuses de Arton, `AM` Ameaças de Arton,
  `AT` Atlas de Arton, `BE` Bestiário de Arton, seguido da página impressa (`LB147`). Item em dois
  livros: `LB163+HA243`. O brinde no fim do PDF do Bestiário recomeça a numeração: `BEb2` aparece como B2.
- **Nome com `~`:** o texto depois do `~` aparece pequeno ao lado do nome (`"Abraço da noite~Tenebra"`).
- **Formato de cada tabela** está explicado no topo do módulo de dados correspondente.
- **Moedas** usam as siglas dos livros nos dados. A interface traduz os tibares para punhos (P$), os tibares de ouro para tronos (Tr$) e os tibares de cobre para coroas (C$).
- A ordem alfabética é feita automaticamente.

## Arquitetura

O mesmo site, em `site/`, é servido de duas formas. Visual, cores, tabelas, busca, mapa e
outras melhorias de uso valem para as duas. O que é específico de cada peça fica na própria pasta.

| Peça | Código próprio | O que faz | Deploy |
|---|---|---|---|
| GitHub Pages | `.github/workflows/pages.yml` | serve o site, com o mapa | automático a cada push na `main` |
| Google Apps Script | `apps_script/` | API de presets do GitHub Pages, com os presets numa planilha do Google | `clasp`, a partir da `main` |
| Servidor Python | `servidor/` | serve o site e guarda os presets em SQLite, numa só máquina | manual, com Docker, a partir da `main` |

O Apps Script não serve o site: o site chama a API por `fetch`, pelo `site/apps-script.js`,
quando o `PRESETS_API_URL` do `pages.yml` tem o link `/exec` da implantação. Com o link
vazio, o GitHub Pages publica só o catálogo. O Pages publica só `site/`, então nada em
`apps_script/` ou `servidor/` chega à página.
As regras do projeto, o fluxo de trabalho, os testes e o deploy estão no
[CONTRIBUTING.md](CONTRIBUTING.md). Agentes de IA seguem também o [AGENTS.md](AGENTS.md).

## Adicionando ou corrigindo itens

1. Edite o módulo correspondente em `dados/`.
2. Rode `python3 build.py` — ele regenera `site/itens.json` e aponta erros (campo faltando,
   preço em formato estranho, item repetido, grupo que não existe na página).
3. Para ver a página: `cd site && python3 -m http.server` e abra http://localhost:8000.
   É assim que o GitHub Pages serve o site, sem presets. Para testar os presets, use o
   [servidor Python](#servidor-python).
4. Rode `python3 testes/rodar.py` e abra um pull request, como descrito no
   [CONTRIBUTING.md](CONTRIBUTING.md).

Uma categoria ou grupo novo também precisa de uma tabela (ou de um nome no `data-g`) em
`site/index.html`; o `build.py` avisa quando falta.

A API do Apps Script confere os presets com o catálogo de quando foi implantada. Depois do merge
de itens, grupos ou categorias novos, [atualize a API](#google-apps-script): até lá, ela recusa
os presets que mexem neles.

## Publicação

### Google Apps Script

O Apps Script é a API de presets do site no GitHub Pages: guarda os presets publicados numa
planilha privada do Google Sheets. Quem abre o site entra direto como **Jogador**. Para criar,
editar e publicar presets, clique em **Entrar como mestre** no canto superior direito e
informe a chave. O botão **Sair do modo mestre** volta ao modo Jogador. A chave fica na
memória da página, e cada recarga volta ao modo Jogador e busca os presets publicados
mais recentes.

**Preparar a conta**

1. Crie uma planilha no Google Sheets e mantenha o compartilhamento como **Restrito**.
   Copie o ID entre `/d/` e `/edit` no endereço da planilha. A aba **Presets publicados**
   será criada na primeira publicação.
2. Crie um projeto independente em [Google Apps Script](https://script.google.com/home/projects/create).
   Em **Configurações do projeto**, copie o **ID do script**. Esse ID vai no `.clasp.json`.
3. Ainda em **Configurações do projeto → Propriedades do script**, adicione `PLANILHA_ID`
   com o ID ou o link completo da planilha e `CHAVE_MESTRE` com o segredo para entrar
   como mestre. A chave aceita de 20 a 256 caracteres entre letras, números, `_` e `-`.
   Você pode gerar uma chave com o comando abaixo.

   ```bash
   python -c "import secrets; print(secrets.token_urlsafe(24))"
   ```

**Enviar o código**

Ative a [API do Apps Script](https://script.google.com/home/usersettings) na conta que
criou o projeto. No primeiro uso do `clasp`, rode `npx --yes @google/clasp@3.2.0 login`
e entre com a conta dona do projeto e da planilha. Use Python 3.10+ e Node.js 20+.
Rode o bloco abaixo no Git Bash de dentro do repositório e cole o ID do script do Bazar
quando solicitado. Ele implanta a versão mais recente da `main`.

```bash
cd "$(git rev-parse --show-toplevel)" &&
git switch main &&
git pull --ff-only &&
python apps_script/preparar.py &&
cd apps_script/dist &&
read -r -p 'Cole o ID do script do Bazar: ' script_id &&
[[ "$script_id" =~ ^[A-Za-z0-9_-]+$ && "$script_id" != ID_DO_SCRIPT ]] &&
printf '{"scriptId":"%s","rootDir":"."}\n' "$script_id" > .clasp.json &&
npx --yes @google/clasp@3.2.0 push --force
```

O `push --force` substitui os arquivos do projeto do Apps Script pela API que o comando
gerou em `apps_script/dist`: `Bazar.js`, `Catalogo.js` e `appsscript.json`. Use-o somente
no projeto dedicado ao Bazar.

**Implantar e usar**

1. No editor Apps Script, clique em **Implantar → Nova implantação → Aplicativo da Web**.
2. Escolha **Executar como: eu** e **Quem pode acessar: qualquer pessoa**. Essa opção
   deixa o site chamar a API sem que os visitantes tenham uma conta Google ativa.
3. Clique em **Implantar**, autorize o acesso à planilha e copie a URL que termina em
   `/exec`. Abra um PR que coloque essa URL no `PRESETS_API_URL` do
   `.github/workflows/pages.yml`. Depois do merge, o site no GitHub Pages ganha os presets.
   Para publicar, abra o site, clique em **Entrar como mestre**, informe a chave, crie um
   preset e clique em **Publicar para a mesa**.
4. Para conferir, abra o site em uma janela anônima e recarregue depois da publicação.
   O preset aparece em **Publicados para a mesa**.

Se o Bazar indicar que a planilha está indisponível, crie um arquivo de script temporário
no editor do Apps Script com a função abaixo. Salve e selecione **testarPlanilhaNoEditor**
no menu ao lado de **Executar**. Faça o teste com a conta que implantou o Bazar.

```javascript
function testarPlanilhaNoEditor() {
  diagnosticarPlanilha_();
}
```

O **Registro de execução** mostra o nome da planilha ou o erro original do Google. Remova
o arquivo temporário depois do teste, antes de publicar uma nova versão.

Para atualizar a API mantendo o link `/exec`, e com ele o `PRESETS_API_URL`, repita o
envio do código e rode os comandos abaixo em `apps_script/dist`. Use o ID da implantação que aparece entre
`/s/` e `/exec` na URL atual do Bazar.

```bash
npx --yes @google/clasp@3.2.0 list-deployments &&
read -r -p 'Cole o ID da implantação atual: ' deployment_id &&
[[ "$deployment_id" =~ ^[A-Za-z0-9_-]+$ ]] &&
npx --yes @google/clasp@3.2.0 update-deployment "$deployment_id"
```

Depois de implantar, marque o commit que foi ao ar com uma tag `apps-script-…`, como
descrito em [Deploy no CONTRIBUTING.md](CONTRIBUTING.md#deploy).

Quem abrir o link `/exec` diretamente, como os jogadores faziam quando o Apps Script servia o
site inteiro, vê uma página que leva ao site no GitHub Pages. Os presets já publicados ficam
na planilha e continuam valendo. Rascunhos ainda não publicados ficam no navegador, associados
ao endereço em que foram criados: antes de trocar a versão antiga pela API, o mestre precisa
publicar os rascunhos que quiser manter. Publicações da versão SQLite ficam no banco dela.

[Documentação do Google sobre aplicativos da Web](https://developers.google.com/apps-script/guides/web)

### GitHub Pages

O workflow em `.github/workflows/pages.yml` publica a pasta `site/` no GitHub Pages
a cada push em `main` (ative em *Settings → Pages → Source: GitHub Actions*). Com o
`PRESETS_API_URL` do workflow vazio, o site sai só como catálogo. Com o link `/exec` da API
do Apps Script, o deploy gera o `site/config.js`, e o site ganha os presets e o botão
**Entrar como mestre**.

### Servidor Python

**Testar a publicação de presets localmente**

```bash
export VESTULIA_MASTER_KEY="$(python3 -c 'import secrets; print(secrets.token_urlsafe(24))')"
printf '%s\n' "$VESTULIA_MASTER_KEY"
python3 servidor/servidor.py
```

Abra http://localhost:3000 e use a chave exibida para publicar. O banco local fica em
`.vestulia/presets.sqlite3` e sobrevive a reinícios. Sem `VESTULIA_MASTER_KEY`, o servidor
continua exibindo os presets já publicados e desativa novas publicações.

**Hospedar a versão compartilhada**

Hospede o `servidor/Dockerfile`, com a raiz do repositório como contexto de build, em um
serviço com HTTPS e monte um volume persistente em
`/data`, gravável pelo UID `10001`. Configure `VESTULIA_MASTER_KEY` como segredo do
servidor, com uma chave aleatória gerada conforme o exemplo acima, e entregue a chave
apenas ao mestre. O app serve tanto o catálogo quanto a API. Use uma instância com o
volume montado e aponte todos os jogadores para o endereço dessa instalação.

Para subir o mesmo contêiner em um servidor Docker, com `VESTULIA_MASTER_KEY` já
definida no ambiente e um proxy HTTPS na frente do serviço:

```bash
docker build -f servidor/Dockerfile -t bazar-vestulia .
docker volume create vestulia-dados
docker run -d --name bazar-vestulia --restart unless-stopped \
  -p 127.0.0.1:3000:3000 -v vestulia-dados:/data \
  -e VESTULIA_MASTER_KEY bazar-vestulia
```

Se a instalação mudar de endereço, os rascunhos existentes continuarão no navegador
associados ao endereço anterior. As publicações ficam no volume do servidor.

---
Tormenta20 e seus suplementos são publicados pela Jambô Editora. Este é um material de fã para uso em mesa.
