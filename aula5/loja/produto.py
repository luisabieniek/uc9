"""Modelo do domínio da loja em objetos."""

class Produto:
    def __init__(self, nome, quantidade):
        # TODO: nome precisa ser texto não vazio (ValueError).
        # TODO: quantidade precisa ser int positivo; bool não conta (QuantidadeInvalida).
        self.nome = nome
        self._quantidade = quantidade

    @property
    def quantidade(self):
        return self._quantidade

    def retirar(self, quantidade):
        # TODO: validar a retirada; recusar acima do disponível SEM alterar o estado;
        #       subtrair e devolver o restante.
        return None

    def __repr__(self):
        # TODO: devolver algo como Produto('Camiseta', 3).
        return super().__repr__()
