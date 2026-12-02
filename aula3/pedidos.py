"""A03: processa pedidos em sequência. O cliente relatou saldo negativo."""
from retirada import pode_retirar, saldo_apos_retirada


def processar_pedidos(disponivel, pedidos):
    aceitos = []
    for pedido in pedidos:
        if pode_retirar(disponivel, pedido):
            disponivel = saldo_apos_retirada(disponivel, pedido)
            aceitos.append(pedido)
    return disponivel, aceitos


if __name__ == "__main__":
    saldo, aceitos = processar_pedidos(3, [2, 5, -1])
    print("Aceitos:", aceitos)
    print("Saldo final:", saldo)