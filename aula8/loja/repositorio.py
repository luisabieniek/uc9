"""Itens do banco como objetos do domínio (A05). Valores sempre por parâmetro, nunca colados no SQL."""
from kits.modelo import Kit


def inserir_item(con, kit_id, item):
    # item é um ItemKit da A05: ele já validou nome e quantidade.
    # Insira no kit_id com %s para cada valor e devolva o id gerado pelo banco.
    ...


def buscar_itens(con, kit_id, trecho):
    # Devolva [(id, nome, quantidade), ...] dos itens DESTE kit cujo nome contém o trecho,
    # em ordem de id. O trecho vem do usuário: ele vai como valor, nunca dentro do SQL.
    ...


def carregar_kit(con, kit_id):
    # Monte um Kit (A05) com o nome do kit e os seus itens, na ordem de id.
    # Kit que não existe: LookupError.
    ...
