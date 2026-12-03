"""Testes do modelo em objetos. Rode da raiz: python -m unittest -v"""
import unittest

from loja.produto import Produto
from loja.loja import Loja
from regras.regras import QuantidadeInvalida


class ProdutoTests(unittest.TestCase):
    def test_criacao_e_retirada(self):
        produto = Produto("Camiseta", 2)
        self.assertEqual(produto.retirar(1), 1)
        self.assertEqual(produto.quantidade, 1)

    def test_retirar_tudo(self):
        produto = Produto("Camiseta", 2)
        self.assertEqual(produto.retirar(2), 0)
        self.assertEqual(produto.quantidade, 0)

    def test_nome_vazio(self):
        with self.assertRaises(ValueError):
            Produto("", 2)

    def test_quantidade_invalida(self):
        for quantidade in (0, -1, True):
            with self.assertRaises(QuantidadeInvalida):
                Produto("Camiseta", quantidade)

    def test_retirada_invalida(self):
        produto = Produto("Camiseta", 3)

        for quantidade in (0, -1, 4):
            with self.assertRaises(QuantidadeInvalida):
                produto.retirar(quantidade)

            self.assertEqual(produto.quantidade, 3)

    def test_quantidade_protegida(self):
        produto = Produto("Camiseta", 3)

        with self.assertRaises(AttributeError):
            produto.quantidade = 10

    def test_repr(self):
        produto = Produto("Camiseta", 3)
        self.assertEqual(repr(produto), "Produto('Camiseta', 3)")


class LojaTests(unittest.TestCase):
    def test_adicionar_produto(self):
        loja = Loja("Roupas")
        produto = loja.adicionar("Camiseta", 3)

        self.assertIs(loja.produtos[0], produto)

    def test_lojas_independentes(self):
        loja1 = Loja("Roupas")
        loja2 = Loja("Acessorios")

        loja1.adicionar("Camiseta", 3)

        self.assertEqual(len(loja1.produtos), 1)
        self.assertEqual(len(loja2.produtos), 0)

    def test_produtos_protegidos(self):
        loja = Loja("Roupas")

        with self.assertRaises(AttributeError):
            loja.produtos.append(Produto("Camiseta", 3))


class Regressao(unittest.TestCase):
    def test_produtos_nao_compartilhados(self):
        roupas = Loja("Roupas")
        acessorios = Loja("Acessorios")

        produto = roupas.adicionar("Camiseta", 3)

        self.assertNotIn(produto, acessorios.produtos)


if __name__ == "__main__":
    unittest.main()