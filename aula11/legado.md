"""Janela de itens herdada. Uso: python janela_legado.py"""
import configparser
from tkinter import ttk

import customtkinter as ctk
import mysql.connector

config = configparser.ConfigParser()
config.read('banco.ini', encoding='utf-8')
con = mysql.connector.connect(**config['mysql'])

janela = ctk.CTk()
janela.title('Kits de manutenção')
janela.geometry('760x460')

cur = con.cursor()
cur.execute('SELECT id, nome FROM kit ORDER BY nome, id')
kits = {f'{nome} (kit {kit_id})': kit_id for kit_id, nome in cur.fetchall()}

topo = ctk.CTkFrame(janela)
topo.pack(fill='x', padx=12, pady=12)
ctk.CTkLabel(topo, text='Kit').pack(side='left', padx=(12, 8))

lista = ttk.Treeview(janela, columns=('nome', 'quantidade'), show='headings')
lista.heading('nome', text='Item')
lista.heading('quantidade', text='Quantidade')
lista.grid(row=1, column=0, padx=12, pady=6)


def mostrar(escolha):
    cur.execute('SELECT id, nome, quantidade FROM item WHERE kit_id = %s ORDER BY id', (kits[escolha],))
    for item_id, nome, quantidade in cur.fetchall():
        lista.insert('', 'end', values=(nome, quantidade))


escolha = ctk.CTkComboBox(topo, values=list(kits), width=280, state='readonly', command=mostrar)
escolha.pack(side='left', pady=10)
escolha.set(next(iter(kits)))
mostrar(escolha.get())

janela.mainloop()
