"""Script herdado: busca itens de um kit pelo nome.

Uso: python buscar.py KIT TRECHO
Relatos do suporte:
- python buscar.py 1 "D'Avila" termina com erro de sintaxe do MySQL;
- python buscar.py 1 "' OR 1=1 -- " mostra itens do kit 2.
"""
import sys

import mysql.connector

con = mysql.connector.connect(host='localhost', user='kits_app', password='troque-esta-senha', database='kits')
cur = con.cursor()
kit, trecho = sys.argv[1], sys.argv[2]
cur.execute(f"SELECT id, nome, quantidade FROM item WHERE kit_id = {kit} AND nome LIKE '%{trecho}%'")
for linha in cur.fetchall():
    print(linha)
con.close()
