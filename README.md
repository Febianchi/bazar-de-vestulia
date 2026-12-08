# Bazar de Vestulia

Catálogo de **Tormenta20** com referências ao Livro Básico, Heróis de Arton,
Deuses de Arton e Ameaças de Arton.

- **Mapa** abre o site com um mapa regional de Vestulia e controles de zoom na própria aba.
- **Bazar** reúne equipamentos, alquimia, esotéricos, poções e pergaminhos, vestuário, alimentação, animais e veículos.
- **Cidade** reúne estalagens, estábulos, serviços de magia, melhorias e materiais especiais.
- **Empório do Ithelos** reúne itens mágicos específicos, encantos e maldições. A entrada fica no símbolo dourado abaixo do título.

Passe o mouse, toque ou use o teclado para focar o nome de uma entrada e consultar sua descrição.

## Presets

Selecione **Mestre** no canto superior direito para criar um preset. Em um preset ativo,
use **Editar** na linha do item para definir disponibilidade e preço, ou **Adicionar item**
para incluir uma entrada própria. No modo **Jogador**, o catálogo exibe os preços do preset
selecionado e apenas os itens disponíveis. **Catálogo original** abre a lista sem os ajustes.

Os rascunhos e a seleção ficam no navegador. Com o servidor de presets configurado,
selecione um rascunho no modo **Mestre** e use **Publicar para a mesa** com a chave
do mestre. Depois de editar o rascunho, use **Republicar para a mesa** para atualizar
a mesma versão compartilhada. Ao recarregar o site, os jogadores encontram os presets
em **Publicados para a mesa** no seletor **Preset**. A leitura está aberta a quem
acessa o endereço do site.

## Como o projeto funciona

```
dados/data1.py   armas, munições, armaduras e escudos, itens gerais
dados/data2.py   alquimia, esotéricos, vestuário, alimentação, animais e veículos, serviços
dados/data3.py   itens superiores: melhorias e materiais especiais
dados/data4.py   poções e pergaminhos; itens mágicos específicos
dados/data5.py   encantos e maldições (armas, armaduras, esotéricos, acessórios)
build.py         gera site/itens.json a partir dos dados e confere erros
servidor.py      serve o catálogo e guarda os presets publicados em SQLite
site/index.html  mapa, abas, categorias e tabelas do catálogo
site/catalogo.css  visual e layout responsivo
site/catalogo.js   abas, busca, filtros e pop-ups
site/itens.json  gerado pelo build.py — não edite à mão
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

## Adicionando ou corrigindo itens

1. Edite o módulo correspondente em `dados/`.
2. Rode `python3 build.py` — ele regenera `site/itens.json` e aponta erros (campo faltando,
   preço em formato estranho, item repetido, grupo que não existe na página).
3. Para ver a página: `cd site && python3 -m http.server` e abra http://localhost:8000.
4. Abra um pull request.

Uma categoria ou grupo novo também precisa de uma tabela (ou de um nome no `data-g`) em
`site/index.html`; o `build.py` avisa quando falta.

## Publicação

O workflow em `.github/workflows/pages.yml` publica o catálogo estático no GitHub Pages
a cada push em `main`. Essa hospedagem permite usar os rascunhos locais.

### Testar a publicação de presets localmente

```bash
export VESTULIA_MASTER_KEY="$(python3 -c 'import secrets; print(secrets.token_urlsafe(24))')"
printf '%s\n' "$VESTULIA_MASTER_KEY"
python3 servidor.py
```

Abra http://localhost:3000 e use a chave exibida para publicar. O banco local fica em
`.vestulia/presets.sqlite3` e sobrevive a reinícios. Sem `VESTULIA_MASTER_KEY`, o servidor
continua exibindo os presets já publicados e desativa novas publicações.

### Hospedar a versão compartilhada

Hospede o `Dockerfile` em um serviço com HTTPS e monte um volume persistente em
`/data`, gravável pelo UID `10001`. Configure `VESTULIA_MASTER_KEY` como segredo do
servidor, com uma chave aleatória gerada conforme o exemplo acima, e entregue a chave
apenas ao mestre. O app serve tanto o catálogo quanto a API. Use uma instância com o
volume montado e aponte todos os jogadores para o endereço dessa instalação.

Para subir o mesmo contêiner em um servidor Docker, com `VESTULIA_MASTER_KEY` já
definida no ambiente e um proxy HTTPS na frente do serviço:

```bash
docker build -t bazar-vestulia .
docker volume create vestulia-dados
docker run -d --name bazar-vestulia --restart unless-stopped \
  -p 127.0.0.1:3000:3000 -v vestulia-dados:/data \
  -e VESTULIA_MASTER_KEY bazar-vestulia
```

Se a instalação mudar de endereço, os rascunhos existentes continuarão no navegador
associados ao endereço anterior. As publicações ficam no volume do servidor.

---
Tormenta20 e seus suplementos são publicados pela Jambô Editora. Este é um material de fã para uso em mesa.
