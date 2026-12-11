"""Script herdado: transfere unidades de um item para outro kit e anota no histórico.

Uso: python transferir.py ITEM_ID KIT_DESTINO QUANTIDADE
Relatos do suporte:
- transferir 1 Cabo do item 1 para o kit 9, que não existe, mostrou Falhou, mas o kit 1 ficou com um Cabo a menos;
- duas pessoas trocando Cabos entre os kits 1 e 2 ao mesmo tempo: algumas transferências mostraram Falhou
  com Deadlock found, e a contagem de Cabos não fechou no fim do dia.
"""
import sys

import mysql.connector

from kits.banco import conexao_banco
from kits.repositorio import retirar


def transferir(con, item_id, kit_destino, quantidade):
    cur = con.cursor()
    retirar(con, item_id, quantidade)
    cur.execute('CREATE TABLE IF NOT EXISTS movimentacao ('
                'id INT AUTO_INCREMENT PRIMARY KEY, origem_id INT NOT NULL, destino_id INT NOT NULL, '
                'quantidade INT NOT NULL, momento TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP)')
    cur.execute('SELECT nome FROM item WHERE id = %s', (item_id,))
    nome = cur.fetchall()[0][0]
    cur.execute('UPDATE item SET quantidade = quantidade + %s WHERE kit_id = %s AND nome = %s',
                (quantidade, kit_destino, nome))
    if cur.rowcount == 0:
        cur.execute('INSERT INTO item (kit_id, nome, quantidade) VALUES (%s, %s, %s)',
                    (kit_destino, nome, quantidade))
        destino_id = cur.lastrowid
    else:
        cur.execute('SELECT id FROM item WHERE kit_id = %s AND nome = %s', (kit_destino, nome))
        destino_id = cur.fetchall()[0][0]
    cur.execute('INSERT INTO movimentacao (origem_id, destino_id, quantidade) VALUES (%s, %s, %s)',
                (item_id, destino_id, quantidade))


def main(argumentos):
    with conexao_banco() as con:
        try:
            transferir(con, int(argumentos[0]), int(argumentos[1]), int(argumentos[2]))
            print('Transferido.')
        except mysql.connector.Error as erro:
            print('Falhou:', erro)


if __name__ == '__main__':
    main(sys.argv[1:])
