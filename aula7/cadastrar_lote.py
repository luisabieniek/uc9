"""Script herdado: cadastra um lote de itens.

Relato do suporte: depois de rodar este script, apareceu no banco um item do kit 99,
que não existe. O esquema da A06 tem REFERENCES e o script liga o PRAGMA.
"""
import sqlite3

LOTE = [
    "INSERT INTO item (kit_id, nome, quantidade) VALUES (99, 'Projetor', 1)",
    "INSERT INTO item (kit_id, nome, quantidade) VALUES (1, 'Mouse', 2)",
]

with sqlite3.connect('kits.db') as con:
    for comando in LOTE:
        con.execute(comando)
    con.execute('PRAGMA foreign_keys = ON')

total = con.execute('SELECT count(*) FROM item').fetchone()[0]
print('Lote gravado. Itens no banco:', total)
