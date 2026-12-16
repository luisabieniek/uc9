"""A janela ligada ao MySQL: cada teste recria as tabelas no banco de teste."""
import unittest
from pathlib import Path

from abrir_janela import fontes
from loja.banco import conexao_banco, ler_config
from loja.janela import JanelaItens
from tests.test_janela import fechar

RAIZ = Path(__file__).resolve().parent.parent
TESTE = ler_config()


def comandos(script):
    texto = (RAIZ / 'sql' / script).read_text(encoding='utf-8')
    linhas = [l for l in texto.splitlines() if not l.strip().startswith('--')]
    return [c.strip() for c in '\n'.join(linhas).split(';') if c.strip()]


class TestFontes(unittest.TestCase):
    def setUp(self):
        self.gravar(*comandos('esquema.sql'))
        with conexao_banco(TESTE) as con:
            cur = con.cursor()
            cur.execute("INSERT INTO Loja (id, nome) VALUES (1, 'Graffita'), (2, 'Brechó Vintage')")
            cur.execute(
                "INSERT INTO Produto (id_produto, id_loja, nome, quantidade, preco, descricao) VALUES "
                "(1, 1, 'Camiseta', 3, 50.00, 'Camiseta'), (2, 1, 'Calça', 2, 80.00, 'Calça'), "
                "(3, 2, 'Camiseta', 5, 45.00, 'Camiseta')"
            )
        self.lojas, self.itens, self.anotar = fontes(TESTE)

    def gravar(self, *sqls):
        with conexao_banco(TESTE) as con:
            cur = con.cursor()
            for sql in sqls:
                cur.execute(sql)

    def test_lojas_em_ordem_alfabetica(self):
        self.gravar("INSERT INTO Loja (nome) VALUES ('Almoxarifado')")
        nomes = [nome for _, nome in self.lojas()]
        self.assertEqual(nomes, sorted(nomes))

    def test_itens_so_da_loja_pedida(self):
        self.assertEqual(self.itens(2), [(3, 'Camiseta', 5)])
        self.assertEqual(self.itens(99), [])

    def test_itens_refletem_gravacao_nova(self):
        antes = self.itens(1)
        self.gravar(
            "INSERT INTO Produto (id_loja, nome, quantidade, preco, descricao) "
            "VALUES (1, 'Bermuda', 4, 30.00, 'Bermuda')"
        )
        depois = self.itens(1)
        self.assertEqual(len(depois), len(antes) + 1)

    def test_janela_mostra_os_itens_do_banco(self):
        janela = JanelaItens(self.lojas, self.itens, self.anotar)
        self.addCleanup(fechar, janela)
        janela.update()
        primeira_loja_id = self.lojas()[0][0]
        itens_esperados = [(str(i), n, str(q)) for i, n, q in self.itens(primeira_loja_id)]
        linhas = [tuple(janela.lista.item(i, 'values')) for i in janela.lista.get_children()]
        self.assertEqual(linhas, [(n, q) for _, n, q in itens_esperados])
