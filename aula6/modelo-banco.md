# Modelo do banco dos kits

## Tabela Loja
| coluna | tipo | regra |
|---|---|---|
| id | INTEGER | PK |
| nome | Text  | not null  |

## Tabela Produto
| coluna | tipo | regra |
|---|---|---|
| id_produto | INTEGER | PK  |
| id_loja | INTEGER | FK  |
| nome | text | not null  |
| quantidade | INTEGER |  not null |
| preco  | DECIMAL |  not null |
| descricao  | text  | not null |

## Cardinalidade
Uma loja possui vários Produtos.

Cada produto pertence a uma Loja.

Loja  1:N Produtos
