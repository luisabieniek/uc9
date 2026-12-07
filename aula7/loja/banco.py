"""Conexão com o banco dos kits."""
import sqlite3
from contextlib import contextmanager
from pathlib import Path


def caminho_banco():
    # Devolva o caminho de kits.db na raiz do projeto, calculado a partir deste arquivo.
    ...


def abrir(caminho):
    # Recuse um caminho que não existe, sem criar arquivo.
    # Abra a conexão, ligue as chaves estrangeiras nela e devolva a conexão.
    ...


@contextmanager
def conexao_banco(caminho=None):
    # Use abrir() com o caminho recebido ou com caminho_banco().
    # Terminou bem: grave. Deu erro: desfaça e deixe o erro seguir.
    # Em qualquer caso, feche a conexão.
    ...
