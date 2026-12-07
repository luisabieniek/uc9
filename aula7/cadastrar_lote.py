"""Script herdado: cadastra um lote de itens.
"""
import sqlite3
from loja.banco import conexao_banco, caminho_banco

LOTE = [
   (2, "camiseta dos Simpsonz", 3, 50.90, "Camiseta algodao"),
   (1, "calca do Agostinho",    2, 150.90, "Calca jeans"),
]

try:
    with conexao_banco(caminho_banco()) as conexao:
        conexao.executemany(
            "INSERT INTO Produto (id_loja, nome, quantidade, preco, descricao) VALUES (?, ?, ?, ?, ?)",
            LOTE
        )
        total = conexao.execute("SELECT COUNT(*) FROM Produto").fetchone()[0]
    print("lote gravado com sucesso. Total de itens:", total)

except sqlite3.IntegrityError as e:
    print("Erro de integridade:", e)