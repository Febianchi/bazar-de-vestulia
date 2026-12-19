# Bazar de Vestulia

Catálogo de **Tormenta20** com referências ao Livro Básico, Heróis de Arton,
Deuses de Arton e Ameaças de Arton.

- **Mapa** abre o site com um mapa regional de Vestulia e controles de zoom na própria aba.
  A versão do Apps Script não inclui o mapa e abre direto no Bazar.
- **Bazar** reúne equipamentos, alquimia, esotéricos, poções e pergaminhos, vestuário, alimentação, animais e veículos.
- **Cidade** reúne estalagens, estábulos, serviços de magia, melhorias e materiais especiais.
- **Empório do Ithelos** reúne itens mágicos específicos, encantos e maldições. A entrada fica no símbolo dourado abaixo do título.

Em **Bazar → Alimentação**, as receitas de culinária avançada de *Heróis de Arton*
(pp. 305–309) incluem CD, ingredientes e custo de preparo. O preço da tabela corresponde
à compra de uma porção pronta.

Passe o mouse, toque ou use o teclado para focar o nome de uma entrada e consultar sua descrição.

## Presets

Os presets aparecem nas hospedagens com servidor de presets: Apps Script ou `servidor.py`.
No GitHub Pages o site é só o catálogo, sem o seletor Jogador/Mestre.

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
dados/data4.py   poções e pergaminhos; itens mágicos específicos
dados/data5.py   encantos e maldições (armas, armaduras, esotéricos, acessórios)
build.py         gera site/itens.json a partir dos dados e confere erros
site/index.html  mapa, abas, categorias e tabelas do catálogo
site/catalogo.css  visual e layout responsivo
site/catalogo.js   abas, busca, filtros e pop-ups
site/mapa.js       zoom e arraste do mapa regional
site/presets.js    presets do mestre, ativos só com servidor de presets
site/itens.json  gerado pelo build.py — não edite à mão

apps_script/     hospedagem no Google Apps Script (presets numa planilha do Google)
servidor/        hospedagem com servidor Python e SQLite, também em Docker
.github/workflows/pages.yml  publicação no GitHub Pages
```

Os itens moram em `dados/`. Cada linha é uma tupla. Um exemplo de arma:

```python
("Cimitarra", "LB147", "T$ 15", "1d6", "18", "—", "Corte", "1", "Ágil",
 "Espada de lâmina curva e gume muito afiado."),
```

- **Fonte:** `LB` Livro Básico, `HA` Heróis de Arton, `DA` Deuses de Arton, `AM` Ameaças de Arton,
  seguido da página impressa (`LB147`). Item em dois livros: `LB163+HA243`.
- **Nome com `~`:** o texto depois do `~` aparece pequeno ao lado do nome (`"Abraço da noite~Tenebra"`).
- **Formato de cada tabela** está explicado no topo do módulo de dados correspondente.
- **Moedas** usam as siglas dos livros nos dados. A interface traduz os tibares para punhos (P$), os tibares de ouro para tronos (Tr$) e os tibares de cobre para coroas (C$).
- A ordem alfabética é feita automaticamente.

## Arquitetura

O mesmo site atende três hospedagens. Visual, cores, tabelas, busca, mapa e outras
melhorias de uso ficam em `site/` e valem para todas. O que é específico de cada uma
fica na própria pasta.

| Hospedagem | Código próprio | Presets | Mapa | Deploy |
|---|---|---|---|---|
| GitHub Pages | `.github/workflows/pages.yml` | não | sim | automático a cada push na `main` |
| Google Apps Script | `apps_script/` | sim, numa planilha do Google | não | `clasp`, a partir da `main` |
| Servidor Python | `servidor/` | sim, em SQLite | sim | manual, com Docker, a partir da `main` |

Regras para contribuir:

- **Tudo em `site/` precisa funcionar sem backend.** O GitHub Pages serve a pasta como
  arquivos estáticos. Recursos que dependem de servidor, como os presets, só aparecem
  quando a página encontra o `vestuliaHost` do Apps Script ou a API `api/presets` do
  `servidor.py`.
- O GitHub Pages publica só `site/`. Nada em `apps_script/` ou `servidor/` chega à página.
- Os trechos de `site/index.html` entre `<!-- mapa:inicio -->` e `<!-- mapa:fim -->`
  ficam fora do pacote do Apps Script. Mudanças no mapa precisam manter os marcadores,
  cada um em sua própria linha. O `preparar.py` interrompe o empacotamento se o mapa
  aparecer fora deles.
- Há uma única branch principal, a `main`. Mudanças entram por pull request, e cada
  hospedagem é implantada a partir dela.

## Adicionando ou corrigindo itens

1. Edite o módulo correspondente em `dados/`.
2. Rode `python3 build.py` — ele regenera `site/itens.json` e aponta erros (campo faltando,
   preço em formato estranho, item repetido, grupo que não existe na página).
3. Para ver a página: `cd site && python3 -m http.server` e abra http://localhost:8000.
   É assim que o GitHub Pages serve o site, sem presets. Para testar os presets, use o
   [servidor Python](#servidor-python).
4. Abra um pull request.

Uma categoria ou grupo novo também precisa de uma tabela (ou de um nome no `data-g`) em
`site/index.html`; o `build.py` avisa quando falta.

## Publicação

### Google Apps Script

O Apps Script hospeda o site e usa uma planilha privada do Google Sheets para guardar
os presets publicados. Quem abre o link entra direto como **Jogador**. Para criar,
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

O `push --force` substitui os arquivos do projeto do Apps Script pelo pacote que o
comando gerou. Use-o somente no projeto dedicado ao Bazar.

**Implantar e usar**

1. No editor Apps Script, clique em **Implantar → Nova implantação → Aplicativo da Web**.
2. Escolha **Executar como: eu** e **Quem pode acessar: qualquer pessoa**. Essa opção
   dá acesso de jogador pelo link aos visitantes sem uma conta Google ativa.
3. Clique em **Implantar**, autorize o acesso à planilha e copie a URL que termina em
   `/exec`. Compartilhe a URL com os jogadores. Para publicar, clique em **Entrar como mestre**,
   informe a chave, crie um preset e clique em **Publicar para a mesa**.
4. Para conferir, abra a URL em uma janela anônima e recarregue
   depois da publicação. O preset aparece em **Publicados para a mesa**.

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

Para atualizar o site mantendo o link `/exec`, repita o envio do código e rode os
comandos abaixo em `apps_script/dist`. Use o ID da implantação que aparece entre
`/s/` e `/exec` na URL atual do Bazar.

```bash
npx --yes @google/clasp@3.2.0 list-deployments &&
read -r -p 'Cole o ID da implantação atual: ' deployment_id &&
[[ "$deployment_id" =~ ^[A-Za-z0-9_-]+$ ]] &&
npx --yes @google/clasp@3.2.0 update-deployment "$deployment_id"
```

Rascunhos de outro endereço ficam no navegador
associados àquele endereço e publicações da versão SQLite ficam no banco anterior.

[Documentação do Google sobre aplicativos da Web](https://developers.google.com/apps-script/guides/web)

### GitHub Pages

O workflow em `.github/workflows/pages.yml` publica a pasta `site/` no GitHub Pages
a cada push em `main` (ative em *Settings → Pages → Source: GitHub Actions*). Essa hospedagem não tem servidor de presets, então o site abre
direto como catálogo, sem o modo mestre.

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
