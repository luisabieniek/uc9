"""Conexão com o MySQL dos kits: lê banco.ini, grava ou desfaz e fecha."""
import configparser
from contextlib import contextmanager
from pathlib import Path

import mysql.connector


def caminho_config():
    # Devolva o banco.ini da raiz do projeto, calculado a partir deste arquivo (como na A07).
    ...


def ler_config(secao='mysql', caminho=None):
    # Recuse com FileNotFoundError um banco.ini que não existe, dizendo como criar.
    # Leia o arquivo com configparser e devolva um dicionário com
    # host, port (inteiro), user, password e database da seção pedida.
    ...


@contextmanager
def conexao_banco(config=None):
    # Conecte com a configuração recebida ou com ler_config().
    # Terminou bem: grave. Deu erro: desfaça e deixe o erro seguir.
    # Em qualquer caso, feche a conexão.
    ...
