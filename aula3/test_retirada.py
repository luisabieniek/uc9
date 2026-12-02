"""A03: testes por partição e valor-limite, e o teste de regressão do defeito."""
import unittest

from pedidos import processar_pedidos
from retirada import pode_retirar, saldo_apos_retirada


class PodeRetirar(unittest.TestCase):
    def test_pedido_dentro_da_faixa_e_aceito(self):
        self.assertIs(pode_retirar(3, 2), True)
        self.assertEqual(saldo_apos_retirada(3, 2), 1)

    def test_pedido_zero_e_recusado(self):
        self.assertIs(pode_retirar(3, 0), False)
        self.assertEqual(saldo_apos_retirada(3, 0), 3)

    def test_pedido_negativo_e_recusado(self):
        self.assertIs(pode_retirar(3, -1), False)
        self.assertEqual(saldo_apos_retirada(3, -1), 3)

    def test_pedido_acima_do_disponivel_e_recusado(self):
        self.assertIs(pode_retirar(3, 5), False)
        self.assertEqual(saldo_apos_retirada(3, 5), 3)

    def test_limite_1_e_aceito(self):
        self.assertIs(pode_retirar(3, 1), True)
        self.assertEqual(saldo_apos_retirada(3, 1), 2)

    def test_limite_igual_ao_disponivel_e_aceito(self):
        self.assertIs(pode_retirar(3, 3), True)
        self.assertEqual(saldo_apos_retirada(3, 3), 0)

    def test_limite_disponivel_mais_1_e_recusado(self):
        self.assertIs(pode_retirar(3, 4), False)
        self.assertEqual(saldo_apos_retirada(3, 4), 3)

    def test_estoque_zerado_recusa(self):
        self.assertIs(pode_retirar(0, 1), False)
        self.assertEqual(saldo_apos_retirada(0, 1), 0)


class Regressao(unittest.TestCase):
    def test_saldo_nao_fica_negativo(self):
        saldo, aceitos = processar_pedidos(3, [2, 5, -1])
        self.assertEqual(aceitos, [2])
        self.assertEqual(saldo, 1)


if __name__ == "__main__":
    unittest.main()