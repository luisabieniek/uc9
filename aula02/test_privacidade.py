"""A02: cada teste vem de um critério de aceite da RN de privacidade. Não altere; acrescente."""
import unittest

from privacidade import NECESSARIOS, campos_sem_finalidade, parece_dado_pessoal


class CamposSemFinalidade(unittest.TestCase):
    # CA-P01: dado um cabeçalho com colunas extras, devolve só as extras, na ordem.
    def test_devolve_colunas_extras_na_ordem(self):
        cabecalho = ["codigo", "email", "descricao", "telefone", "quantidade"]
        self.assertEqual(campos_sem_finalidade(cabecalho, NECESSARIOS), ["email", "telefone"])

    # CA-P02: maiúsculas e espaços nas pontas não tornam uma coluna necessária em extra.
    def test_ignora_maiusculas_e_espacos(self):
        self.assertEqual(campos_sem_finalidade([" Codigo ", "DESCRICAO", "quantidade"], NECESSARIOS), [])

    # CA-P03: cabeçalho só com o necessário não gera alerta.
    def test_cabecalho_minimo_nao_gera_alerta(self):
        self.assertEqual(campos_sem_finalidade(["codigo", "descricao", "quantidade"], NECESSARIOS), [])


class PareceDadoPessoal(unittest.TestCase):
    # CA-P04: e-mail e CPF em qualquer parte do texto são detectados.
    def test_detecta_email_e_cpf(self):
        self.assertTrue(parece_dado_pessoal("operador1@exemplo.test"))
        self.assertTrue(parece_dado_pessoal("conferir com 000.000.000-00"))

    # CA-P05: dados do domínio não geram falso alarme.
    def test_dados_do_dominio_nao_sao_pessoais(self):
        for valor in ("EQ-001", "Notebook didatico", "3", "", "lampada fraca"):
            with self.subTest(valor=valor):
                self.assertFalse(parece_dado_pessoal(valor))


if __name__ == "__main__":
    unittest.main()