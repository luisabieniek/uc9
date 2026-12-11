# Acrescente ao fim do seu kits/repositorio.py da A09.

"""Repositório de lojas e produtos."""

import mysql.connector
from loja.modelo import Loja
from loja.regras import QuantidadeInvalida


class LojaComProdutos(Exception):
    """A loja ainda possui produtos cadastrados."""


def inserir_produto(con, id_loja, produto):
    cur = con.cursor()
    cur.execute(
        "INSERT INTO Produto (id_loja, nome, quantidade, preco, descricao) VALUES (%s, %s, %s, %s, %s)",
        (id_loja, produto.nome, produto.quantidade, produto.preco, produto.descricao),
    )
    return cur.lastrowid


def buscar_produtos(con, id_loja, trecho):
    cur = con.cursor()
    cur.execute(
        "SELECT id_produto, nome, quantidade FROM Produto WHERE id_loja = %s AND nome LIKE %s ORDER BY id_produto",
        (id_loja, f"%{trecho}%"),
    )
    return cur.fetchall()


def carregar_loja(con, id_loja):
    cur = con.cursor()
    cur.execute("SELECT nome FROM Loja WHERE id = %s", (id_loja,))
    linha = cur.fetchone()

    if not linha:
        raise LookupError(f"Loja {id_loja} não encontrada.")

    cur.execute(
        "SELECT nome, quantidade FROM Produto WHERE id_loja = %s ORDER BY id_produto",
        (id_loja,),
    )

    loja = Loja(linha[0])

    for nome, quantidade in cur.fetchall():
        loja.adicionar(nome, quantidade)

    return loja


def retirar(con, id_produto, quantidade):
    if type(quantidade) is not int or quantidade <= 0:
        raise QuantidadeInvalida("Quantidade inválida.")

    cur = con.cursor()
    cur.execute(
        "UPDATE Produto SET quantidade = quantidade - %s WHERE id_produto = %s AND quantidade >= %s",
        (quantidade, id_produto, quantidade),
    )

    alterado = cur.rowcount

    cur.execute(
        "SELECT quantidade FROM Produto WHERE id_produto = %s",
        (id_produto,),
    )

    linha = cur.fetchone()

    if not linha:
        raise LookupError(f"Produto {id_produto} não encontrado.")

    if alterado == 0:
        raise QuantidadeInvalida("Saldo insuficiente.")

    return linha[0]


def remover_produto(con, id_produto):
    cur = con.cursor()
    cur.execute(
        "DELETE FROM Produto WHERE id_produto = %s",
        (id_produto,),
    )

    if cur.rowcount == 0:
        raise LookupError(f"Produto {id_produto} não encontrado.")


def remover_loja(con, id_loja):
    cur = con.cursor()

    try:
        cur.execute(
            "DELETE FROM Loja WHERE id = %s",
            (id_loja,),
        )

    except mysql.connector.Error as erro:
        if erro.errno == 1451:
            raise LojaComProdutos("A loja ainda possui produtos.") from erro

        raise

    if cur.rowcount == 0:
        raise LookupError(f"Loja {id_loja} não encontrada.")

def transferir(con, id_produto, loja_destino, quantidade):
    """Transfere unidades de um produto para outra loja e registra a movimentação."""

    if type(quantidade) is not int or quantidade <= 0:
        raise QuantidadeInvalida("Quantidade inválida.")

    cur = con.cursor()

    cur.execute(
        "SELECT id_loja, nome, quantidade, preco, descricao "
        "FROM Produto WHERE id_produto = %s FOR UPDATE",
        (id_produto,),
    )

    origem = cur.fetchone()

    if not origem:
        raise LookupError(f"Produto {id_produto} não encontrado.")

    id_loja, nome, saldo, preco, descricao = origem

    if id_loja == loja_destino:
        raise ValueError("A loja de destino deve ser diferente da origem.")

    if saldo < quantidade:
        raise QuantidadeInvalida("Saldo insuficiente.")

    cur.execute(
        "UPDATE Produto SET quantidade = quantidade - %s "
        "WHERE id_produto = %s",
        (quantidade, id_produto),
    )

    cur.execute(
        "SELECT id_produto FROM Produto "
        "WHERE id_loja = %s AND nome = %s "
        "ORDER BY id_produto LIMIT 1 FOR UPDATE",
        (loja_destino, nome),
    )

    destino = cur.fetchone()

    if destino:
        destino_id = destino[0]

        cur.execute(
            "UPDATE Produto SET quantidade = quantidade + %s "
            "WHERE id_produto = %s",
            (quantidade, destino_id),
        )

    else:
        try:
            cur.execute(
                "INSERT INTO Produto "
                "(id_loja, nome, quantidade, preco, descricao) "
                "VALUES (%s, %s, %s, %s, %s)",
                (loja_destino, nome, quantidade, preco, descricao),
            )

            destino_id = cur.lastrowid

        except mysql.connector.Error as erro:
            if erro.errno == 1452:
                raise LookupError(
                    f"Loja {loja_destino} não encontrada."
                ) from erro

            raise

    cur.execute(
        "INSERT INTO movimentacao (origem_id, destino_id, quantidade) "
        "VALUES (%s, %s, %s)",
        (id_produto, destino_id, quantidade),
    )

    return destino_id