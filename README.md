# Bazar de Vestulia

Compêndio de todos os itens compráveis de **Tormenta20** — Livro Básico, Heróis de Arton,
Deuses de Arton e Ameaças de Arton — numa página só, no visual dos livros. Passe o mouse
(ou toque) no nome de um item para ler o que ele faz.

## Como o projeto funciona

```
dados/data1.py   armas, munições, armaduras e escudos, itens gerais
dados/data2.py   alquimia, esotéricos, vestuário, alimentação, animais e veículos, serviços
dados/data3.py   itens superiores: melhorias e materiais especiais
build.py         gera site/itens.json a partir dos dados e confere erros
site/index.html  a página (visual, busca, filtros e pop-ups)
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
- **Formato de cada tabela:** está explicado no topo de `data1.py`, `data2.py` e `data3.py`.
- A ordem alfabética é feita automaticamente.

## Adicionando ou corrigindo itens

1. Edite `dados/data1.py`, `dados/data2.py` ou `dados/data3.py`.
2. Rode `python3 build.py` — ele regenera `site/itens.json` e aponta erros (campo faltando,
   preço em formato estranho, item repetido, grupo que não existe na página).
3. Para ver a página: `cd site && python3 -m http.server` e abra http://localhost:8000.
4. Abra um pull request.

Uma categoria ou grupo novo também precisa de uma tabela (ou de um nome no `data-g`) em
`site/index.html`; o `build.py` avisa quando falta.

## Regras da casa

- **Descrições com palavras próprias.** Os pop-ups resumem as regras para consulta rápida.
  Não copie o texto dos livros — é material protegido da Jambô Editora.
- **Não suba PDFs dos livros** para o repositório.
- Conferência opcional contra os PDFs: coloque-os numa pasta `pdfs/` (fora do git) e rode
  `python3 build.py --check-pdf` (ajuste os nomes dos arquivos em `build.py`).

## Publicação

Cada push na branch `main` publica a página no GitHub Pages pelo workflow em
`.github/workflows/pages.yml` (ative em *Settings → Pages → Source: GitHub Actions*).

---
Tormenta20 e seus suplementos são publicados pela Jambô Editora. Este é um material de fã para uso em mesa.
