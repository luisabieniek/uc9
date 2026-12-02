# Backlog inicial do Catálogo de Roupas do Graffita

## H1 — Cadastrar roupa

Como responsável pelo catálogo, quero cadastrar uma roupa com nome e preço para incluí-la na listagem.

- Dado um formulário com nome “Jaqueta jeans” e preço de R$ 49,90, quando clico em Salvar, então a jaqueta aparece na listagem com esse preço.
- Dado um formulário com nome preenchido e preço de R$ 0,00, quando clico em Salvar, então o sistema informa o erro e nenhum cadastro é criado (recusa proposta).

## H2 — Consultar roupas

Como responsável pelo catálogo, quero listar as roupas e consultar pelo nome para localizar uma peça cadastrada.

- Dado um catálogo com “Jaqueta jeans” e “Calça cargo”, quando busco “Jaqueta”, então a lista mostra a jaqueta com seu preço.
- Dado que estou vendo a lista, quando tento buscar com apenas espaços, então o sistema pede um termo e mantém a lista exibida (recusa proposta). O botão Listar todas serve para voltar à lista completa.

## H3 — Editar roupa

Como responsável pelo catálogo, quero editar nome ou preço de uma roupa para corrigir seu cadastro.

- Dado que selecionei “Jaqueta jeans” a R$ 49,90, quando altero o preço para R$ 59,90 e salvo, então a listagem mostra o preço atualizado no mesmo cadastro.
- Dado que nenhuma roupa está selecionada, quando aciono Editar, então o sistema pede que eu selecione uma roupa e nenhum cadastro é alterado (recusa proposta).

## Definição de pronto da dupla

1. Outra pessoa executa e confere os critérios de aceite da história.
2. Os testes automatizados relacionados passam com `python -m unittest -v`.
3. O README informa como executar e testar, e a dupla conferiu os comandos.
4. A outra pessoa da dupla revisou a alteração e registrou o resultado da revisão.

## Quadro inicial

| A fazer | Fazendo | Revisão | Pronto |
|---|---|---|---|
| H1 — Cadastrar roupa · H2 — Consultar roupas · H3 — Editar roupa | — | — | — |
