import tkinter as tk
from tkinter import ttk

janela = tk.Tk()
janela.title('Acervo das filiais')
janela.geometry('640x400')

FILIAIS = {'Centro': [('Guia de Redes', 2), ('Atlas', 1)], 'Norte': [('Guia de Redes', 1)]}

janela.grid_columnconfigure(0, weight=1)

topo = ttk.Frame(janela)
topo.grid(row=0, column=0, columnspan=2, sticky='ew', padx=12, pady=12)
ttk.Label(topo, text='Filial').grid(row=0, column=0, padx=(12, 8), pady=10)
filial = ttk.Combobox(topo, values=list(FILIAIS), state='readonly')
filial.grid(row=0, column=1, pady=10)
filial.set('Centro')

lista = ttk.Treeview(janela, columns=('titulo', 'exemplares'), show='headings')
lista.heading('titulo', text='Título')
lista.heading('exemplares', text='Exemplares')
lista.grid(row=1, column=0, sticky='nsew', padx=12, pady=(0, 12))
janela.grid_rowconfigure(1, weight=1)

for titulo, exemplares in FILIAIS['Centro']:
    lista.insert('', 'end', values=(titulo, exemplares))

lado = ttk.Frame(janela)
lado.grid(row=1, column=1, sticky='ns', padx=(0, 12), pady=(0, 12))
ttk.Label(lado, text='Título').grid(row=0, column=0, sticky='w', padx=12, pady=(12, 0))
ttk.Entry(lado).grid(row=1, column=0, padx=12, pady=(0, 12))
ttk.Button(lado, text='Emprestar', state='disabled').grid(row=2, column=0, padx=12)

rodape = ttk.Label(janela, text='2 títulos · 3 exemplares', anchor='w')
rodape.grid(row=2, column=0, columnspan=2, sticky='ew', padx=16, pady=(0, 10))

ttk.Label(janela, text='Aviso').grid(row=3, column=0, columnspan=2)

janela.mainloop()