import sqlite3
from contextlib import contextmanager
from pathlib import Path


def caminho_banco():
    return Path(__file__).parent.parent / "kits.db"


def abrir(caminho):
    if not Path(caminho).exists():
        raise FileNotFoundError(f"Banco não encontrado: {caminho}")
    conexao = sqlite3.connect(caminho)
    conexao.execute("PRAGMA foreign_keys = ON")
    return conexao


@contextmanager
def conexao_banco(caminho):
    conexao = abrir(caminho)
    try:
        yield conexao
        conexao.commit()
    except Exception:
        conexao.rollback()
        raise
    finally:
        conexao.close()
