# Acrescente ao fim do seu kits/banco.py da A08 (mysql.connector e conexao_banco já estão lá).

"""Conexão com o MySQL dos kits: lê banco.ini, grava ou desfaz e fecha."""
import configparser
from contextlib import contextmanager
from pathlib import Path

import mysql.connector


def caminho_config():
    return Path(__file__).parent.parent / "banco.ini"


def ler_config(secao='mysql', caminho=None):
    caminho = caminho or caminho_config()
    if not Path(caminho).exists():
        raise FileNotFoundError(
            f"Arquivo '{caminho}' não encontrado. "
            "Crie um banco.ini com [mysql] host, port, user, password e database."
        )
    config = configparser.ConfigParser()
    config.read(caminho)
    return {
        "host":     config[secao]["host"],
        "port":     int(config[secao]["port"]),
        "user":     config[secao]["user"],
        "password": config[secao]["password"],
        "database": config[secao]["database"],
    }


@contextmanager
def conexao_banco(config=None):
    conexao = mysql.connector.connect(**(config or ler_config()))
    try:
        yield conexao
        conexao.commit()
    except Exception:
        conexao.rollback()
        raise
    finally:
        conexao.close()


DEADLOCK = 1213


def em_transacao(operacao, config=None, tentativas=3):
    for tentativa in range(tentativas):
        try:
            with conexao_banco(config) as con:
                return operacao(con)

        except mysql.connector.Error as erro:
            if erro.errno != DEADLOCK or tentativa == tentativas - 1:
                raise