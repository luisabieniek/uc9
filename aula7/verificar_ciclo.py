"""Prova que uma falha no meio do bloco não deixa o lote pela metade."""
import sqlite3

from loja.banco import conexao_banco,caminho_banco


def contar_itens():
    # Conte os itens em uma conexão própria.
    try:
        with conexao_banco(caminho_banco()) as conexao:
            return print(f"Itens cadastrados: {conexao.execute("SELECT COUNT(*) FROM Produto").fetchone()[0]}")
    except: 
        return 0
    


def main():
    # 1. Mostre "Itens antes: N".
    # 2. Em UM bloco: insira um item válido no kit 1 e depois um item no kit 99.
    # 3. Capture só o erro de integridade e mostre "Recusado: ...".
    # 4. Mostre "Itens depois: N", contado de novo.
    ...


if __name__ == '__main__':
    contar_itens()
    main()
