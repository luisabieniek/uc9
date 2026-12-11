# E se o produto fosse só desativado?

## O SQL

Para implementar a exclusão lógica, seria necessário adicionar uma coluna
que indica se o produto está ativo.

```sql
ALTER TABLE Produto
ADD COLUMN ativo BOOLEAN NOT NULL DEFAULT TRUE;
```

Em vez de utilizar DELETE, a remoção seria realizada com UPDATE:

```sql
UPDATE Produto
SET ativo = FALSE
WHERE id_produto = 1 AND ativo = TRUE;
```

## O que mais teria de mudar

### Repositório

- `inserir_produto()`: cadastrar os produtos como ativos por padrão.
- `buscar_produtos()`: retornar somente produtos ativos.
- `carregar_loja()`: carregar somente os produtos ativos da loja.
- `retirar()`: permitir retiradas somente de produtos ativos.
- `remover_produto()`: substituir o DELETE pelo UPDATE que desativa o produto.
- `remover_loja()`: considerar também os produtos desativados, pois eles continuam vinculados à loja pela chave estrangeira.

### Testes

- Verificar se novos produtos são cadastrados como ativos.
- Verificar se produtos desativados não aparecem nas buscas.
- Verificar se produtos desativados não são carregados na loja.
- Garantir que não seja possível retirar estoque de produtos desativados.
- Verificar se a remoção altera o estado do produto sem apagar o registro.
- Verificar se lojas com produtos ativos ou inativos continuam protegidas contra exclusão.
- Manter o teste de concorrência das retiradas.

## Quando vale a pena

A exclusão lógica vale a pena quando é necessário preservar o histórico
dos produtos, recuperar registros desativados ou realizar auditorias.

No projeto de lojas e produtos, seria útil para manter o histórico de
produtos que deixaram de ser comercializados.

A vantagem é preservar os dados e permitir sua recuperação.
A desvantagem é aumentar a complexidade das consultas, dos testes e das
regras de remoção, além de manter registros desativados no banco.