"""Três técnicos retiram um produto ao mesmo tempo, com saldo 2."""

import threading

from loja.banco import conexao_banco
from loja.regras import QuantidadeInvalida
from loja.repositorio import retirar

PRODUTO = 1


def saldo():
    with conexao_banco() as con:
        cur = con.cursor()
        cur.execute(
            "SELECT quantidade FROM Produto WHERE id_produto = %s",
            (PRODUTO,)
        )

        linha = cur.fetchone()

        if not linha:
            raise LookupError("Produto não encontrado.")

        return linha[0]


def main():
    with conexao_banco() as con:
        cur = con.cursor()
        cur.execute(
            "UPDATE Produto SET quantidade = 2 WHERE id_produto = %s",
            (PRODUTO,)
        )

    antes = saldo()
    print(f"Saldo antes: {antes}")

    largada = threading.Barrier(3)
    resultados = []

    def tecnico():
        largada.wait()

        try:
            with conexao_banco() as con:
                retirar(con, PRODUTO, 1)

            resultados.append("aceita")

        except QuantidadeInvalida:
            resultados.append("recusada")

    tecnicos = [
        threading.Thread(target=tecnico)
        for _ in range(3)
    ]

    for t in tecnicos:
        t.start()

    for t in tecnicos:
        t.join()

    aceitas = resultados.count("aceita")
    recusadas = resultados.count("recusada")
    depois = saldo()

    print(f"Retiradas aceitas: {aceitas}")
    print(f"Retiradas recusadas: {recusadas}")
    print(f"Saldo depois: {depois}")

    if depois == antes - aceitas and aceitas == 2 and recusadas == 1:
        print("Estoque confere")
    else:
        print("ERRO: resultado das retiradas inconsistente")


if __name__ == '__main__':
    main()