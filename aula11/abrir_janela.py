"""Abre a janela de itens com os dados do MySQL. Uso: python abrir_janela.py"""
from loja.banco import conexao_banco
from loja.janela import JanelaItens
from loja.repositorio import listar_lojas, listar_itens


def fontes(config=None):
    """As três funções que a janela pede: lojas(), itens(loja_id) e anotar(loja_id, nome, quantidade)."""

    def lojas():
        with conexao_banco(config) as con:
            return listar_lojas(con)

    def itens(loja_id):
        with conexao_banco(config) as con:
            return listar_itens(con, loja_id)

    def anotar(loja_id, nome, quantidade):
        print(f'Para gravar na loja {loja_id}: {nome} ({quantidade})')

    return lojas, itens, anotar


if __name__ == '__main__':
    JanelaItens(*fontes()).mainloop()
