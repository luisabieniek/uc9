"""Transfere unidades de um produto para outra loja e anota no histórico.

Uso: python transferir.py ITEM_ID LOJA_DESTINO QUANTIDADE

Defeitos encontrados no script legado:
- Defeito 1 (rollback ausente): o except capturava o erro de FK (loja inexistente) e imprimia
  'Falhou', mas o conexao_banco já havia feito commit do retirar() antes do erro — o produto
  de origem perdia unidades sem o destino receber nada.
  Evidência: transferir.py 1 9 1 mostrou 'Falhou: 1452 FK constraint' e item 1 ficou com 2 (era 3).

- Defeito 2 (deadlock não retentado): o except só capturava mysql.connector.Error e imprimia
  'Falhou', sem retentar. Com raise no lugar do print, o erro subia sem rollback garantido e
  sem nova tentativa — a contagem de Cabos não fechava no fim do dia.
  Evidência: com raise, traceback IntegrityError 1452 sem rollback; com deadlock, contagem
  de Cabos divergia após execuções concorrentes.
"""
import sys

from loja.banco import em_transacao
from loja.repositorio import transferir


def main(argumentos):
    try:
        item_id      = int(argumentos[0])
        loja_destino = int(argumentos[1])
        quantidade   = int(argumentos[2])
    except (IndexError, ValueError):
        print("Uso: python transferir.py ITEM_ID LOJA_DESTINO QUANTIDADE")
        return

    try:
        destino_id = em_transacao(lambda con: transferir(con, item_id, loja_destino, quantidade))
        print(f"Transferido para o produto {destino_id}.")
    except (LookupError, ValueError) as erro:
        print("Recusado:", erro)


if __name__ == '__main__':
    main(sys.argv[1:])
