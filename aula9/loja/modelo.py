class Produto:
    def __init__(self, nome, quantidade):
        self.nome = nome
        self.quantidade = quantidade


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
