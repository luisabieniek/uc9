"""Testes do repositório: cada teste recria as tabelas no banco de teste."""
import unittest
from pathlib import Path

import mysql.connector

from loja.banco import conexao_banco, ler_config
from loja.repositorio import buscar_produtos, carregar_loja, inserir_produto

RAIZ = Path(__file__).resolve().parent.parent
TESTE = ler_config()
TESTE['database'] = 'uc9_teste'

def comandos(script):
    texto = (RAIZ / 'sql' / script).read_text(encoding='utf-8')
    linhas = [l for l in texto.splitlines() if not l.strip().startswith('--')]
    return [c.strip() for c in '\n'.join(linhas).split(';') if c.strip()]


class TestRepositorio(unittest.TestCase):
    def setUp(self):
        with conexao_banco(TESTE) as con:
            cur = con.cursor()
            for script in ('esquema.sql',):
                for comando in comandos(script):
                    cur.execute(comando)
            cur.execute("INSERT INTO Loja (id, nome) VALUES (1, 'Graffita'), (2, 'Brechó Vintage')")

    def contar_produtos(self):
        with conexao_banco(TESTE) as con:
            cur = con.cursor()
            cur.execute('SELECT count(*) FROM Produto')
            return cur.fetchone()[0] #type: ignore

    def test_inserir_devolve_o_id_e_grava(self):
        class P:
            nome, quantidade, preco, descricao = 'Camiseta', 3, 50.00, 'Camiseta algodão'
        with conexao_banco(TESTE) as con:
            novo = inserir_produto(con, 1, P())
        with conexao_banco(TESTE) as con:
            self.assertEqual(buscar_produtos(con, 1, 'Camiseta'), [(novo, 'Camiseta', 3)])

    def test_apostrofo_e_um_caractere_comum(self):
        class P:
            nome, quantidade, preco, descricao = "Cabo D'Avila", 1, 10.00, 'Cabo'
        with conexao_banco(TESTE) as con:
            inserir_produto(con, 2, P())
            nomes = [nome for _, nome, _ in buscar_produtos(con, 2, "D'Avila")]
        self.assertEqual(nomes, ["Cabo D'Avila"])

    def test_carregar_loja_monta_o_objeto_do_dominio(self):
        class P:
            nome, quantidade, preco, descricao = 'Camiseta', 3, 50.00, 'Camiseta algodão'
        with conexao_banco(TESTE) as con:
            inserir_produto(con, 1, P())
            loja = carregar_loja(con, 1)
        self.assertEqual(loja.nome, 'Graffita')
        self.assertEqual([p.nome for p in loja.produtos], ['Camiseta'])

    def test_carregar_loja_inexistente_levanta_lookup_error(self):
        with conexao_banco(TESTE) as con:
            with self.assertRaises(LookupError):
                carregar_loja(con, 99)