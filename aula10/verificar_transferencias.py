"""Dois técnicos trocam Cabos entre os kits ao mesmo tempo, em sentidos opostos: nenhum Cabo some nem aparece."""
import threading

from kits.banco import conexao_banco, em_transacao
from kits.repositorio import transferir

CABO_KIT_1, CABO_KIT_2 = 1, 3
VEZES = 5


def consultar(sql):
    # Rode a consulta numa conexão própria e devolva o primeiro valor como int.
    ...


def main():
    # 1. Ponha os dois Cabos com 10 e mostre "Cabos antes: N" (a soma dos Cabos).
    #    Guarde também quantas movimentações já existem.
    # 2. Crie dois técnicos (threads) que esperam na mesma threading.Barrier(2):
    #    um transfere 1 Cabo do CABO_KIT_1 para o kit 2, VEZES vezes; o outro, do CABO_KIT_2 para o kit 1.
    #    Cada transferência é um em_transacao próprio. Conte as feitas e as que terminaram com erro.
    # 3. Mostre "Transferências feitas: N", "Transferências com erro: N", "Cabos depois: N"
    #    e "Movimentações novas: N".
    # 4. Mostre "Total confere" se a soma não mudou e há uma movimentação nova por transferência feita;
    #    senão, "ERRO: o estoque não fecha".
    ...


if __name__ == '__main__':
    main()
