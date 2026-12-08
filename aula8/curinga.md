# A busca por 100%

## O que a busca trouxe e por quê

Ao buscar pelo trecho `100%`, o MySQL interpreta o `%` como curinga do `LIKE`, trazendo todos os produtos cujo nome começa com `100` — ou seja, mais resultados do que o esperado.

## A mudança em buscar_produtos

Para tratar o `%` como caractere literal, ele deve ser escapado com `\` antes de montar o parâmetro:

```python
trecho_escapado = trecho.replace('%', r'\%').replace('_', r'\_')
cur.execute(
    "SELECT id_produto, nome, quantidade FROM Produto WHERE id_loja = %s AND nome LIKE %s ORDER BY id_produto",
    (id_loja, f"%{trecho_escapado}%"),
)
```

## O teste

```python
def test_percentual_e_um_caractere_comum(self):
    class P:
        nome, quantidade, preco, descricao = '100% Algodão', 2, 30.00, 'Camiseta'
    with conexao_banco(TESTE) as con:
        inserir_produto(con, 1, P())
        resultados = buscar_produtos(con, 1, '100%')
    self.assertEqual(len(resultados), 1)
    self.assertEqual(resultados[0][1], '100% Algodão')
```
