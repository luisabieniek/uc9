"""A03: complete as duas funções depois de escrever o pseudocódigo.

Contrato: disponivel é inteiro não negativo; solicitada é inteiro.
None é uma lacuna intencional e faz o programa mostrar PENDENTE.
"""


def pode_retirar(disponivel, solicitada):
    return solicitada > 0 and solicitada <= disponivel


def saldo_apos_retirada(disponivel, solicitada):
    if pode_retirar(disponivel, solicitada):
        return disponivel - solicitada
    return disponivel


if __name__ == "__main__":
    casos = [(3, 2), (3, 4), (3, 3), (3, 0), (0, 1), (3, -1)]
    for disponivel, solicitada in casos:
        permitida = pode_retirar(disponivel, solicitada)
        saldo = saldo_apos_retirada(disponivel, solicitada)
        print("Disponivel:", disponivel, "| Solicitada:", solicitada,
              "| Permitida:", "PENDENTE" if permitida is None else permitida,
              "| Saldo:", "PENDENTE" if saldo is None else saldo)