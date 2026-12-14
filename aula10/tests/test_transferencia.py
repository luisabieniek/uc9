"""Testes da transferência entre lojas: cada teste recria as tabelas no banco de teste."""
import threading
import unittest
from pathlib import Path

import mysql.connector

from loja.banco import conexao_banco, em_transacao, ler_config
from loja.regras import QuantidadeInvalida
from loja.repositorio import transferir

RAIZ = Path(__file__).resolve().parent.parent
TESTE = ler_config()

ESTOQUE_INICIAL = [
    (1, 1, 'Camiseta', 5),
    (2, 2, 'Camiseta', 3),
    (3, 1, 'Calça',    2),
]


def comandos(script):
    texto = (RAIZ / 'sql' / script).read_text(encoding='utf-8')
    linhas = [l for l in texto.splitlines() if not l.strip().startswith('--')]
    return [c.strip() for c in '\n'.join(linhas).split(';') if c.strip()]


def deadlock():
    return mysql.connector.errors.InternalError(msg='Deadlock found when trying to get lock', errno=1213)


class TestTransferencia(unittest.TestCase):
    def setUp(self):
        with conexao_banco(TESTE) as con:
            cur = con.cursor()
            for comando in comandos('esquema.sql'):
                cur.execute(comando)
            cur.execute("INSERT INTO Loja (id, nome) VALUES (1, 'Graffita'), (2, 'Brechó Vintage')")
            cur.executemany(
                "INSERT INTO Produto (id_produto, id_loja, nome, quantidade, preco, descricao) "
                "VALUES (%s, %s, %s, %s, 50.00, 'Produto teste')",
                ESTOQUE_INICIAL,
            )

    def consultar(self, sql, valores=()):
        with conexao_banco(TESTE) as con:
            cur = con.cursor()
            cur.execute(sql, valores)
            return cur.fetchall()

    def estoque(self):
        return self.consultar(
            'SELECT id_produto, id_loja, nome, quantidade FROM Produto ORDER BY id_produto'
        )

    def historico(self):
        return self.consultar(
            'SELECT origem_id, destino_id, quantidade FROM movimentacao ORDER BY id'
        )

    def transferir(self, id_produto, loja_destino, quantidade):
        return em_transacao(lambda con: transferir(con, id_produto, loja_destino, quantidade), TESTE)

    def test_soma_no_produto_de_mesmo_nome_do_destino(self):
        self.assertEqual(self.transferir(1, 2, 2), 2)
        self.assertEqual(self.estoque(), [
            (1, 1, 'Camiseta', 3),
            (2, 2, 'Camiseta', 5),
            (3, 1, 'Calça', 2),
        ])
        self.assertEqual(self.historico(), [(1, 2, 2)])

    def test_cria_o_produto_quando_o_destino_nao_tem(self):
        novo = self.transferir(3, 2, 1)
        self.assertEqual(
            self.consultar('SELECT id_loja, nome, quantidade FROM Produto WHERE id_produto = %s', (novo,)),
            [(2, 'Calça', 1)],
        )
        self.assertEqual(self.consultar('SELECT quantidade FROM Produto WHERE id_produto = 3'), [(1,)])
        self.assertEqual(self.historico(), [(3, novo, 1)])

    def test_duas_transferencias_do_mesmo_produto_ao_mesmo_tempo(self):
        largada = threading.Barrier(2)
        resultados = []

        def tecnico():
            largada.wait()
            try:
                self.transferir(1, 2, 3)
                resultados.append('transferida')
            except QuantidadeInvalida:
                resultados.append('recusada')
            except Exception as erro:
                resultados.append(repr(erro))

        tecnicos = [threading.Thread(target=tecnico) for _ in range(2)]
        for t in tecnicos:
            t.start()
        for t in tecnicos:
            t.join()
        self.assertEqual(sorted(resultados), ['recusada', 'transferida'])
        self.assertEqual(
            self.consultar('SELECT quantidade FROM Produto WHERE id_produto IN (1, 2) ORDER BY id_produto'),
            [(2,), (6,)],
        )

    def test_deadlock_roda_a_operacao_inteira_de_novo_numa_conexao_nova(self):
        conexoes = []

        def operacao(con):
            conexoes.append(con)
            if len(conexoes) == 1:
                raise deadlock()
            return 'feito'

        self.assertEqual(em_transacao(operacao, TESTE), 'feito')
        self.assertEqual(len(conexoes), 2)
        self.assertIsNot(conexoes[0], conexoes[1])

    # Complete: transferir mais que o saldo levanta QuantidadeInvalida, e nada muda.

    # Complete: transferir para uma loja que não existe levanta LookupError, e nada muda.

    # Complete: em_transacao não tenta de novo um erro que não é deadlock,
    # e desiste depois da terceira vítima de deadlock, deixando o erro 1213 seguir.
