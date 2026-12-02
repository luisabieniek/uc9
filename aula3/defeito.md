# Relatório de defeito

Entrada que reproduz: `processar_pedidos(3, [2, 5, -1])`
Resultado esperado: aceitos=[2], saldo=1
Resultado observado: aceitos=[2, 5], saldo=-4
Hipótese: a condição aceita pedidos que não deveriam passar por usar `or` em vez de `and`
Observação no depurador (pedido, disponivel, condição em cada volta):
| Volta | pedido | disponivel | condição (`or`) |
|---|---|---|---|
| 1 | 2 | 3 | True — correto, 2 > 0 e 2 ≤ 3 |
| 2 | 5 | 1 | True — errado, 5 > 0 basta para aceitar |
| 3 | -1 | -4 | True — errado, -1 ≤ -4 é falso mas -1 > 0 também é falso; porém na prática já chegou com saldo negativo |
Causa: `pedido > 0 or pedido <= disponivel` usa `or`; basta uma das partes ser verdadeira. Pedido 5 passa porque `5 > 0` é True sem verificar o limite. Pedido -1 passaria porque `-1 <= disponivel` pode ser True quando o saldo já ficou negativo. O operador correto é `and`.
Teste de regressão: `test_saldo_nao_fica_negativo` em `test_retirada.py` — falhou antes da correção (aceitos=[2,5]) e passou depois.
Correção: substituiu o `if` defeituoso por `pode_retirar(disponivel, pedido)` e `disponivel -= pedido` por `saldo_apos_retirada(disponivel, pedido)`, reaproveitando a lógica já validada de `retirada.py`.
Evidência de que passou: `python pedidos.py` → Aceitos: [2] / Saldo final: 1; `python -m unittest test_retirada` → 9 testes OK.