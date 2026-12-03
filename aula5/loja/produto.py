"""Modelo do domínio da loja em objetos."""
from regras.regras import QuantidadeInvalida


class Produto:
    def __init__(self, nome, quantidade):
        if not nome:
            raise ValueError("Nome não pode ser vazio.")
        if isinstance(quantidade, bool) or not isinstance(quantidade, int) or quantidade < 1:
            raise QuantidadeInvalida("Quantidade deve ser int positivo.")
        self.nome = nome
        self._quantidade = quantidade

    @property
    def quantidade(self):
        return self._quantidade

    def retirar(self, quantidade):
        if isinstance(quantidade, bool) or not isinstance(quantidade, int) or quantidade < 1 or quantidade > self._quantidade:
            raise QuantidadeInvalida("Retirada inválida.")
        self._quantidade -= quantidade
        return self._quantidade

    def __repr__(self):
        return f"Produto('{self.nome}', {self._quantidade})"
