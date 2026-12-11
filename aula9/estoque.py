"""Script de retirada e remoção de produtos pelo ID."""

import sys

from loja.banco import conexao_banco
from loja.regras import QuantidadeInvalida
from loja.repositorio import (
    retirar,
    remover_produto,
    remover_loja,
    LojaComProdutos
)


def uso():
    print("Uso:")
    print("python estoque.py retirar ID_PRODUTO QUANTIDADE")
    print("python estoque.py remover ID_PRODUTO")
    print("python estoque.py remover-loja ID_LOJA")


def main(argumentos):
    try:
        if len(argumentos) == 3 and argumentos[0] == 'retirar':
            id_produto = int(argumentos[1])
            quantidade = int(argumentos[2])

            with conexao_banco() as con:
                novo_saldo = retirar(con, id_produto, quantidade)

            print("Novo saldo:", novo_saldo)

        elif len(argumentos) == 2 and argumentos[0] == 'remover':
            id_produto = int(argumentos[1])

            with conexao_banco() as con:
                remover_produto(con, id_produto)

            print("Produto removido.")

        elif len(argumentos) == 2 and argumentos[0] == 'remover-loja':
            id_loja = int(argumentos[1])

            with conexao_banco() as con:
                remover_loja(con, id_loja)

            print("Loja removida.")

        else:
            uso()

    except (LookupError, QuantidadeInvalida, LojaComProdutos) as erro:
        print(f"Recusado: {erro}")

    except ValueError:
        uso()


if __name__ == '__main__':
    main(sys.argv[1:])