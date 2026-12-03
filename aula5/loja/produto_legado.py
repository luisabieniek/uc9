"""Versão antiga do produto, ainda usada por um relatório. O cliente relatou itens aparecendo no kit errado."""


class Produto:
    """
    Lista de itens deve ser instaciada junto com a criação do objeto
    isso evita que os itens sejam compartilhados entre instâncias diferentes da classe Produto.
    executar o arquivo agora tem o resultado correto:
    Redes: 3
    Suporte: 0
    """

    def __init__(self, nome):
        self.nome = nome
        self.itens = []

    def adicionar(self, nome, quantidade):
        self.itens.append((nome, quantidade))

    def total(self):
        return sum(quantidade for _, quantidade in self.itens)


if __name__ == "__main__":
    redes = Produto("Redes")
    suporte = Produto("Suporte")
    redes.adicionar("Cabo", 3)
    print("Redes:", redes.total())
    print("Suporte:", suporte.total())
