"""Regras do domínio de kits."""


class QuantidadeInvalida(ValueError):
    """Entrada que não representa uma quantidade inteira positiva."""


def ler_quantidade(texto):
    """Contrato: recebe str; devolve inteiro maior que zero ou levanta QuantidadeInvalida."""
    try:
        valor = int(texto)
    except ValueError as e:
        raise QuantidadeInvalida(f"'{texto}' não é um inteiro válido.") from e
    if valor <= 0:
        raise QuantidadeInvalida(f"A quantidade deve ser maior que zero, recebido: {valor}.")
    return valor