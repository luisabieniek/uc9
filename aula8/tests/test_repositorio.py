"""Testes do repositório: cada teste recria as tabelas no banco kits_teste, nunca no kits."""
import unittest
from pathlib import Path

import mysql.connector

from kits.banco import conexao_banco, ler_config
from kits.modelo import ItemKit
from kits.repositorio import buscar_itens, carregar_kit, inserir_item

RAIZ = Path(__file__).resolve().parent.parent
TESTE = ler_config('teste')


def comandos(script):
    """Os comandos de um arquivo da pasta sql/mysql, sem comentários, um por item."""
    texto = (RAIZ / 'sql' / 'mysql' / script).read_text(encoding='utf-8')
    linhas = [l for l in texto.splitlines() if not l.strip().startswith('--')]
    return [c.strip() for c in '\n'.join(linhas).split(';') if c.strip()]


class TestRepositorio(unittest.TestCase):
    def setUp(self):
        with conexao_banco(TESTE) as con:
            cur = con.cursor()
            for script in ('esquema.sql', 'dados.sql'):
                for comando in comandos(script):
                    cur.execute(comando)

    def contar_itens(self):
        with conexao_banco(TESTE) as con:
            cur = con.cursor()
            cur.execute('SELECT count(*) FROM item')
            return cur.fetchall()[0][0]

    def test_inserir_devolve_o_id_e_grava(self):
        with conexao_banco(TESTE) as con:
            novo = inserir_item(con, 1, ItemKit('Mouse', 2))
        with conexao_banco(TESTE) as con:
            self.assertEqual(buscar_itens(con, 1, 'Mouse'), [(novo, 'Mouse', 2)])

    def test_apostrofo_e_um_caractere_comum(self):
        with conexao_banco(TESTE) as con:
            inserir_item(con, 2, ItemKit("Cabo D'Avila", 1))
            nomes = [nome for _, nome, _ in buscar_itens(con, 2, "D'Avila")]
        self.assertEqual(nomes, ["Cabo D'Avila"])

    def test_carregar_kit_monta_o_objeto_do_dominio(self):
        with conexao_banco(TESTE) as con:
            kit = carregar_kit(con, 1)
        self.assertEqual(kit.nome, 'Treinamento Redes')
        self.assertEqual([item.nome for item in kit.itens], ['Cabo', 'Notebook'])
        self.assertEqual(kit.total(), 5)

    # Complete: no kit 1, buscar Cabo traz só o Cabo do kit 1, e buscar ' OR 1=1 --  não traz nada.

    # Complete: um bloco que insere um item válido e depois um no kit 99 termina em
    # mysql.connector.IntegrityError, e a contagem de itens fica igual.

    # Complete: carregar_kit de um kit que não existe levanta LookupError.
