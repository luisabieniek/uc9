"""Janela de itens do kit (A11). Não sabe SQL: recebe as funções que buscam os dados."""
from tkinter import ttk

import customtkinter as ctk

TITULO = 'Kits de manutenção'


class JanelaItens(ctk.CTk):
    """listar_kits() devolve [(id, nome)]; listar_itens(kit_id) devolve [(id, nome, quantidade)]."""

    def __init__(self, listar_kits, listar_itens):
        # O padrão é 'system', que segue o Windows; a lista (ttk) não acompanha o modo escuro.
        ctk.set_appearance_mode('light')
        super().__init__()
        self._listar_itens = listar_itens
        self._kits = {f'{nome} (kit {kit_id})': kit_id for kit_id, nome in listar_kits()}
        self.title(TITULO)
        self.geometry('760x460')
        # 1. Organize a janela em grade: linha 0 (topo, nas duas colunas), linha 1 (lista à esquerda,
        #    formulário à direita), linha 2 (status, nas duas colunas). Só a lista cresce com a janela.
        # 2. Topo: rótulo Kit e self.kit, um CTkComboBox só de escolha com os rótulos de self._kits,
        #    que chama self.mostrar quando a escolha muda.
        # 3. Lista: self.lista, um ttk.Treeview com as colunas Item e Quantidade e uma barra de rolagem.
        # 4. Formulário: Nome (self.nome), Quantidade (self.quantidade) e o botão self.adicionar,
        #    desligado até a A12.
        # 5. Status: self.status, um CTkLabel. Sem kits, ele diz Nenhum kit cadastrado. e a lista fica vazia;
        #    com kits, a janela abre no primeiro e mostra os itens dele.
        ...

    def kit_atual(self):
        return self._kits.get(self.kit.get())

    def mostrar(self, _escolha=None):
        """Troca o conteúdo da lista pelos itens do kit escolhido e atualiza o status."""
        # Cada linha da lista usa o id do item como iid. Status: '2 itens · 5 unidades' ou '1 item · 5 unidades'.
        ...
