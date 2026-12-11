"""Testes de retirada e remoção pelo id."""

import threading
import unittest

from loja.banco import conexao_banco
from loja.regras import QuantidadeInvalida
from loja.repositorio import LojaComProdutos, remover_produto, remover_loja, retirar
from tests.test_repositorio import TESTE, comandos


class TestRetirada(unittest.TestCase):
    def setUp(self):
        with conexao_banco(TESTE) as con:
            cur = con.cursor()
            for script in ('esquema.sql', 'dados.sql'):
                for comando in comandos(script):
                    cur.execute(comando)

    def consultar(self, sql, valores=()):
        with conexao_banco(TESTE) as con:
            cur = con.cursor()
            cur.execute(sql, valores)
            return cur.fetchall()

    def saldo(self, id_produto):
        return self.consultar(
            'SELECT quantidade FROM Produto WHERE id_produto = %s',
            (id_produto,)
        )[0][0]

    def test_retirar_desconta_e_devolve_o_saldo(self):
        with conexao_banco(TESTE) as con:
            self.assertEqual(retirar(con, 1, 1), 2)

        self.assertEqual(self.saldo(1), 2)
        self.assertEqual(self.saldo(3), 5)

    def test_retirar_tudo_deixa_zero(self):
        with conexao_banco(TESTE) as con:
            self.assertEqual(retirar(con, 2, 2), 0)

        self.assertEqual(self.saldo(2), 0)

    def test_remover_produto_apaga_so_aquela_linha(self):
        with conexao_banco(TESTE) as con:
            remover_produto(con, 1)

        self.assertEqual(
            self.consultar(
                'SELECT id_produto FROM Produto ORDER BY id_produto'
            ),
            [(2,), (3,)]
        )

    def test_tres_tecnicos_ao_mesmo_tempo_nao_perdem_retirada(self):
        largada = threading.Barrier(3)
        resultados = []

        def tecnico():
            largada.wait()
            try:
                with conexao_banco(TESTE) as con:
                    retirar(con, 2, 1)
                resultados.append('retirou')
            except QuantidadeInvalida:
                resultados.append('recusado')

        tecnicos = [
            threading.Thread(target=tecnico)
            for _ in range(3)
        ]

        for t in tecnicos:
            t.start()

        for t in tecnicos:
            t.join()

        self.assertEqual(
            sorted(resultados),
            ['recusado', 'retirou', 'retirou']
        )

        self.assertEqual(self.saldo(2), 0)

    def test_retirar_mais_que_o_saldo(self):
        saldo_anterior = self.saldo(1)

        with self.assertRaises(QuantidadeInvalida):
            with conexao_banco(TESTE) as con:
                retirar(con, 1, saldo_anterior + 1)

        self.assertEqual(self.saldo(1), saldo_anterior)

    def test_produto_inexistente(self):
        with self.assertRaises(LookupError):
            with conexao_banco(TESTE) as con:
                retirar(con, 999, 1)

        with self.assertRaises(LookupError):
            with conexao_banco(TESTE) as con:
                remover_produto(con, 999)

    def test_remover_loja_com_e_sem_produtos(self):
        with self.assertRaises(LojaComProdutos):
            with conexao_banco(TESTE) as con:
                remover_loja(con, 1)

        self.assertEqual(
            self.consultar('SELECT id FROM Loja WHERE id = %s', (1,)),
            [(1,)]
        )

        with conexao_banco(TESTE) as con:
            cur = con.cursor()
            cur.execute(
                'INSERT INTO Loja (nome) VALUES (%s)',
                ('Loja vazia',)
            )
            id_loja = cur.lastrowid

        with conexao_banco(TESTE) as con:
            remover_loja(con, id_loja)

        self.assertEqual(
            self.consultar(
                'SELECT id FROM Loja WHERE id = %s',
                (id_loja,)
            ),
            []
        )


if __name__ == '__main__':
    unittest.main()