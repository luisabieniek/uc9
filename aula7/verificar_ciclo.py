"""Prova que uma falha no meio do bloco não deixa o lote pela metade."""
import sqlite3

from loja.banco import conexao_banco, caminho_banco


def contar_itens():
    # Conte os itens em uma conexão própria.
    try:
        with conexao_banco(caminho_banco()) as conexao:
            return print(f"Itens antes: {conexao.execute('SELECT COUNT(*) FROM Produto').fetchone()[0]}")
    except:
        return 0


def main():
    # 1. Mostre "Itens antes: N".
    contar_itens()
    # 2. Em UM bloco: insira um item válido no kit 1 e depois um item no kit 99.
    try:
        with conexao_banco(caminho_banco()) as conexao:
            conexao.execute("""
                INSERT INTO produto
                (id_loja, nome, quantidade, preco, descricao)
                VALUES (1, 'Camiseta', 3, 59.90, 'Camiseta de algodão')
            """)

            conexao.execute("""
                INSERT INTO produto
                (id_loja, nome, quantidade, preco, descricao)
                VALUES (99, 'Calça', 2, 99.90, 'Calça jeans')
            """)

    # 3. Capture só o erro de integridade e mostre "Recusado: ...".
    except sqlite3.IntegrityError as erro:
        print(f"Recusado: {erro}")
    # 4. Mostre "Itens depois: N", contado de novo.
    contar_itens()


if __name__ == '__main__':
    main()
