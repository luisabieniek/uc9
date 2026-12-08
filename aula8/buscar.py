"""Busca produtos de uma loja pelo nome.

Uso: python buscar.py ID_LOJA TRECHO
"""
import sys

from loja.banco import conexao_banco, caminho_config
from loja.repositorio import buscar_produtos

id_loja, trecho = sys.argv[1], sys.argv[2]

with conexao_banco() as con:
    for linha in buscar_produtos(con, id_loja, trecho):
        print(linha)
