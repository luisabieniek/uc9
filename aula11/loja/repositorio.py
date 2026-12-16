"""Repositório de lojas e produtos."""
import mysql.connector


def listar_lojas(con):
    cur = con.cursor()
    cur.execute('SELECT id, nome FROM Loja ORDER BY nome, id')
    return cur.fetchall()


def listar_itens(con, loja_id):
    cur = con.cursor()
    cur.execute(
        'SELECT id_produto, nome, quantidade FROM Produto WHERE id_loja = %s ORDER BY id_produto',
        (loja_id,),
    )
    return cur.fetchall()
