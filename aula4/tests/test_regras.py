"""Testes de kits.regras e do app. Rode da raiz: python -m unittest -v"""
import unittest

import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from app import descrever
from kits.regras import QuantidadeInvalida, ler_quantidade


class LerQuantidade(unittest.TestCase):
    def test_inteiro_positivo_e_aceito(self):
        self.assertEqual(ler_quantidade("2"), 2)

    def test_espacos_e_sinal_positivo_sao_validos(self):
        self.assertEqual(ler_quantidade(" +3 "), 3)

    def test_zero_levanta_quantidade_invalida(self):
        with self.assertRaises(QuantidadeInvalida):
            ler_quantidade("0")

    def test_negativo_levanta_quantidade_invalida(self):
        with self.assertRaises(QuantidadeInvalida):
            ler_quantidade("-1")

    def test_texto_nao_inteiro_levanta_com_cause(self):
        for texto in ("abc", "3.5"):
            with self.subTest(texto=texto):
                with self.assertRaises(QuantidadeInvalida) as ctx:
                    ler_quantidade(texto)
                self.assertIsInstance(ctx.exception.__cause__, ValueError)

    def test_quantidade_invalida_e_value_error(self):
        self.assertTrue(issubclass(QuantidadeInvalida, ValueError))

    def test_none_levanta_type_error(self):
        with self.assertRaises(TypeError):
            ler_quantidade(None)


class App(unittest.TestCase):
    def test_descrever_valido(self):
        self.assertEqual(descrever("2"), "Quantidade pronta: 2")

    def test_descrever_invalido_comeca_com_entrada_recusada(self):
        self.assertTrue(descrever("abc").startswith("Entrada recusada: 'abc'"))


if __name__ == "__main__":
    unittest.main()