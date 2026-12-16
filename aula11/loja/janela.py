"""Janela de itens da loja (A11). Não sabe SQL: recebe as funções que buscam e gravam os dados."""
from tkinter import ttk

import customtkinter as ctk

TITULO = 'Loja de produtos'


def ler_quantidade(texto):
    """Converte texto para int positivo ou levanta ValueError."""
    try:
        valor = int(texto)
    except ValueError:
        raise ValueError(f'{texto!r} não é um número inteiro')
    if valor <= 0:
        raise ValueError('A quantidade deve ser maior que zero')
    return valor


class JanelaItens(ctk.CTk):
    """listar_lojas() devolve [(id, nome)]; listar_itens(loja_id) devolve [(id, nome, quantidade)];
    adicionar(loja_id, nome, quantidade) grava e devolve o novo item."""

    def __init__(self, listar_lojas, listar_itens, adicionar=None):
        ctk.set_appearance_mode('light')
        super().__init__()
        self._listar_itens = listar_itens
        self._adicionar = adicionar
        self._lojas = {f'{nome} (loja {loja_id})': loja_id for loja_id, nome in listar_lojas()}
        self.title(TITULO)
        self.geometry('760x460')

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # Topo
        topo = ctk.CTkFrame(self)
        topo.grid(row=0, column=0, columnspan=2, sticky='ew', padx=12, pady=12)
        ctk.CTkLabel(topo, text='Loja').grid(row=0, column=0, padx=(12, 8), pady=10)
        self.kit = ctk.CTkComboBox(topo, values=list(self._lojas), width=280,
                                   state='readonly', command=self.mostrar)
        self.kit.grid(row=0, column=1, pady=10)

        # Lista
        frame_lista = ctk.CTkFrame(self, fg_color='transparent')
        frame_lista.grid(row=1, column=0, sticky='nsew', padx=12, pady=(0, 12))
        frame_lista.grid_rowconfigure(0, weight=1)
        frame_lista.grid_columnconfigure(0, weight=1)
        self.lista = ttk.Treeview(frame_lista, columns=('nome', 'quantidade'), show='headings')
        self.lista.heading('nome', text='Item')
        self.lista.heading('quantidade', text='Quantidade')
        self.lista.grid(row=0, column=0, sticky='nsew')
        barra = ttk.Scrollbar(frame_lista, orient='vertical', command=self.lista.yview)
        barra.grid(row=0, column=1, sticky='ns')
        self.lista.configure(yscrollcommand=barra.set)

        # Formulário
        form = ctk.CTkFrame(self)
        form.grid(row=1, column=1, sticky='ns', padx=(0, 12), pady=(0, 12))

        ctk.CTkLabel(form, text='Nome').grid(row=0, column=0, sticky='w', padx=12, pady=(12, 0))
        self.nome = ctk.CTkEntry(form, placeholder_text='Ex.: Camiseta')
        self.nome.grid(row=1, column=0, padx=12, pady=(0, 0))
        self.erro_nome = ctk.CTkLabel(form, text='', text_color='#c62828', wraplength=180)
        self.erro_nome.grid(row=2, column=0, padx=12, sticky='w')

        ctk.CTkLabel(form, text='Quantidade').grid(row=3, column=0, sticky='w', padx=12, pady=(8, 0))
        self.quantidade = ctk.CTkEntry(form, placeholder_text='Ex.: 3')
        self.quantidade.grid(row=4, column=0, padx=12, pady=(0, 0))
        self.erro_quantidade = ctk.CTkLabel(form, text='', text_color='#c62828', wraplength=180)
        self.erro_quantidade.grid(row=5, column=0, padx=12, sticky='w')

        self.adicionar = ctk.CTkButton(form, text='Adicionar', state='disabled',
                                       command=self.confirmar)
        self.adicionar.grid(row=6, column=0, padx=12, pady=(12, 0))
        self.aviso = ctk.CTkLabel(form, text='', text_color='#c62828', wraplength=180)
        self.aviso.grid(row=7, column=0, padx=12, pady=(4, 12), sticky='w')

        # Binds
        self.nome.bind('<Return>', lambda _: self.confirmar())
        self.quantidade.bind('<Return>', lambda _: self.confirmar())
        self.nome.bind('<Key>', lambda _: self.erro_nome.configure(text=''))
        self.quantidade.bind('<Key>', lambda _: self.erro_quantidade.configure(text=''))

        # Status
        self.status = ctk.CTkLabel(self, text='', anchor='w')
        self.status.grid(row=2, column=0, columnspan=2, sticky='ew', padx=16, pady=(0, 10))

        # Inicializa
        if self._lojas:
            self.kit.set(next(iter(self._lojas)))
            self.mostrar()
        else:
            self.status.configure(text='Nenhuma loja cadastrada.')

    def kit_atual(self):
        return self._lojas.get(self.kit.get())

    def mostrar(self, _escolha=None):
        """Troca o conteúdo da lista pelos itens da loja escolhida e atualiza o status."""
        for linha in self.lista.get_children():
            self.lista.delete(linha)
        itens = self._listar_itens(self.kit_atual())
        for item_id, nome, quantidade in itens:
            self.lista.insert('', 'end', iid=str(item_id), values=(nome, quantidade))
        total = sum(q for _, _, q in itens)
        n = len(itens)
        unidade = 'item' if n == 1 else 'itens'
        self.status.configure(text=f'{n} {unidade} · {total} unidades')

    def confirmar(self):
        """Valida os campos e chama adicionar; mostra erros ou limpa e atualiza a lista."""
        erro_n = erro_q = ''
        nome = self.nome.get().strip()
        quantidade_txt = self.quantidade.get().strip()

        if not nome:
            erro_n = 'O nome não pode ser vazio'

        quantidade = None
        try:
            quantidade = ler_quantidade(quantidade_txt)
        except ValueError as e:
            erro_q = str(e)

        self.erro_nome.configure(text=erro_n)
        self.erro_quantidade.configure(text=erro_q)

        if erro_n or erro_q:
            return

        try:
            self._adicionar(self.kit_atual(), nome, quantidade)
        except (LookupError, ValueError) as e:
            self.aviso.configure(text=str(e))
            return

        self.aviso.configure(text='')
        self.erro_nome.configure(text='')
        self.erro_quantidade.configure(text='')
        self.nome.delete(0, 'end')
        self.quantidade.delete(0, 'end')
        self.mostrar()
