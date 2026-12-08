"""Itens do banco como objetos do domínio (A05). Valores sempre por parâmetro, nunca colados no SQL."""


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
    from loja.modelo import Loja
    loja = Loja(linha[0])
    for nome, quantidade in cur.fetchall():
        loja.adicionar(nome, quantidade)
    return loja
