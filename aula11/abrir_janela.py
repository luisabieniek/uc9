"""Abre a janela de itens com os dados do MySQL. Uso: python abrir_janela.py"""
from kits.banco import conexao_banco
from kits.janela import JanelaItens
from kits.repositorio import listar_itens, listar_kits


def fontes(config=None):
    """As duas funções que a janela pede: kits() e itens(kit_id).
    Cada consulta abre e fecha a própria conexão, com conexao_banco(config)."""
    ...


if __name__ == '__main__':
    JanelaItens(*fontes()).mainloop()


# tests/test_fontes.py
"""A janela ligada ao MySQL: cada teste recria as tabelas no kits_teste."""
import unittest

from abrir_janela import fontes
from kits.banco import conexao_banco
from kits.janela import JanelaItens
from tests.test_janela import fechar
from tests.test_repositorio import TESTE, comandos


class TestFontes(unittest.TestCase):
    def setUp(self):
        # Uma conexão esquecida com a transação aberta segura as tabelas e faria o DROP TABLE do esquema
        # esperar para sempre. Com 5 segundos, o teste falha com o erro 1205 em vez de travar.
        self.gravar('SET SESSION lock_wait_timeout = 5',
                    *[c for script in ('esquema.sql', 'dados.sql') for c in comandos(script)])
        self.kits, self.itens = fontes(TESTE)

    def gravar(self, *sqls):
        with conexao_banco(TESTE) as con:
            cur = con.cursor()
            for sql in sqls:
                cur.execute(sql)

    def test_kits_em_ordem_alfabetica(self):
        self.gravar("INSERT INTO kit (nome) VALUES ('Almoxarifado')")
        self.assertEqual([nome for _, nome in self.kits()],
                         ['Almoxarifado', 'Treinamento Redes', 'Treinamento Suporte'])

    def test_itens_so_do_kit_pedido(self):
        self.assertEqual(self.itens(2), [(3, 'Cabo', 5)])
        self.assertEqual(self.itens(99), [])

    # Complete: leia os itens do kit 1, grave um item novo nele com self.gravar e leia de novo:
    # a segunda leitura precisa mostrar o item novo (é o relato 4 da janela herdada).

    # Complete: uma JanelaItens com self.kits e self.itens abre mostrando os itens do kit 1 do banco.
