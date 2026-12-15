import customtkinter as ctk

ctk.set_appearance_mode('dark')
janela = ctk.CTk()
janela.title('Empréstimo')
janela.geometry('440x300')
janela.grid_columnconfigure(1, weight=1)

ctk.CTkLabel(janela, text='Título').grid(row=0, column=0, padx=12, pady=(16, 6), sticky='w')
titulo = ctk.CTkEntry(janela, placeholder_text='Ex.: Atlas')
titulo.grid(row=0, column=1, padx=12, pady=(16, 6), sticky='ew')

ctk.CTkLabel(janela, text='Exemplares').grid(row=1, column=0, padx=12, pady=6, sticky='w')
quantos = ctk.CTkEntry(janela, placeholder_text='Ex.: 2')
quantos.grid(row=1, column=1, padx=12, pady=6, sticky='ew')

resposta = ctk.CTkLabel(janela, text='', anchor='w')
resposta.grid(row=3, column=0, columnspan=2, padx=12, pady=12, sticky='ew')


def emprestar():
    try:
        exemplares = int(quantos.get())
    except ValueError:
        resposta.configure(text=f'{quantos.get()!r} não é um número inteiro', text_color='#c62828')
        quantos.focus_set()
        return
    resposta.configure(text=f'Pedido: {exemplares} × {titulo.get()}', text_color=('gray10', '#DCE4EE'))


botao = ctk.CTkButton(janela, text='Emprestar', command=emprestar)
botao.grid(row=2, column=1, padx=12, pady=6, sticky='e')

titulo.bind('<Return>', lambda _: emprestar())
quantos.bind('<Return>', lambda _: emprestar())

atalhos = ctk.CTkFrame(janela, fg_color='transparent')
atalhos.grid(row=4, column=0, columnspan=2, padx=12, sticky='w')
for coluna, filial in enumerate(('Centro', 'Norte')):
    ctk.CTkButton(atalhos, text=filial, width=90,
                  command=lambda filial=filial: resposta.configure(text=f'Filial: {filial}')).grid(row=0, column=coluna, padx=(0, 8))

janela.mainloop()
