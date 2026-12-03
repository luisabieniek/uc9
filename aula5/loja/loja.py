from loja.produto import Produto


class Loja:
    def __init__(self, nome):
        self.nome = nome
        self._produtos = []

    @property
    def produtos(self):
        return tuple(self._produtos)

    def adicionar(self, nome, quantidade):
        produto = Produto(nome, quantidade)
        self._produtos.append(produto)
        return produto

    def total(self):
        return sum(produto.quantidade for produto in self._produtos)

    def __repr__(self):
        return f"Loja('{self.nome}')"