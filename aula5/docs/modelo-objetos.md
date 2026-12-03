# Modelo em objetos

## Produto
Atributos:
- nome
- preco
- estoque

Métodos:
- repor(quantidade)
- retirar(quantidade)

Invariantes:
- nome não pode ser vazio
- preco > 0
- estoque >= 0

## Loja
Atributos:
- nome
- produtos

Métodos:
- adicionar_produto(produto)
- remover_produto(produto)
- total_produtos()

Invariantes:
- uma loja possui sua própria lista de produtos
- somente objetos Produto podem ser adicionados
- total_produtos() deve corresponder à quantidade de produtos cadastrados

## Relação

Uma Loja tem vários Produtos.

## Previsão

| Passo | Loja A (produtos, total) | Loja B (produtos, total) |
|---|---|---|
| A adiciona Camiseta (3) | [Camiseta], 1 | [], 0 |
| B adiciona Calça (2) | [Camiseta], 1 | [Calça], 1 |
| Camiseta de A retira 1 unidade | [Camiseta], 1 | [Calça], 1 |