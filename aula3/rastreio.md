# Rastreio da retirada

## Pseudocódigo
FUNÇÃO pode_retirar(disponivel, solicitada)
  SE solicitada > 0 E solicitada <= disponivel
    DEVOLVE Verdadeiro
  SENÃO
    DEVOLVE Falso
FIM

FUNÇÃO saldo_apos_retirada(disponivel, solicitada)
  SE pode_retirar(disponivel, solicitada)
    DEVOLVE disponivel - solicitada
  SENÃO
    DEVOLVE disponivel
FIM

## Casos independentes
| Caso | Disponível | Solicitada | Condição | Permitida | Saldo |
|---|---|---|---|---|---|
| C01 | 3 | 2 | 2 > 0 e 2 ≤ 3 | True | 1 |
| C02 | 3 | 4 | 4 > 3 | False | 3 |
| C03 | 3 | 3 | 3 > 0 e 3 ≤ 3 | True | 0 |
| C04 | 3 | 0 | 0 não é > 0 | False | 3 |
| C05 | 0 | 1 | 1 > 0 mas 1 > 0 | False | 0 |
| C06 | 3 | -1 | -1 não é > 0 | False | 3 |

## Pedidos encadeados (início: 3)
| Pedido | Disponível antes | Aceito? | Disponível depois |
|---|---|---|---|
| 2 | 3 | Sim | 1 |
| 5 | 1 | Não | 1 |
| -1 | 1 | Não | 1 |