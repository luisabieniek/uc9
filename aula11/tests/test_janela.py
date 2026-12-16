"""A janela com dados de mentira: roda sem MySQL, mas abre uma janela de verdade por alguns instantes."""
import unittest

from loja.janela import JanelaItens

LOJAS = [(1, 'Graffita'), (2, 'Brechó Vintage')]
ITENS = {1: [(1, 'Camiseta', 3), (2, 'Calça', 2)], 2: [(3, 'Camiseta', 5)]}


def fechar(janela):
    for tarefa in janela.tk.call('after', 'info'):
        janela.after_cancel(tarefa)
    janela.destroy()


class TestJanela(unittest.TestCase):
    def abrir(self, lojas=LOJAS, itens=ITENS, adicionar=None):
        self.pedidos = []

        def listar_itens(loja_id):
            self.pedidos.append(loja_id)
            return itens.get(loja_id, [])

        janela = JanelaItens(lambda: lojas, listar_itens, adicionar)
        self.addCleanup(fechar, janela)
        janela.update()
        return janela

    def linhas(self, janela):
        return [tuple(janela.lista.item(i, 'values')) for i in janela.lista.get_children()]

    def escolher(self, janela, loja_id):
        rotulo = next(r for r in janela.kit.cget('values') if r.endswith(f'(loja {loja_id})'))
        janela.kit.set(rotulo)
        janela.mostrar()

    def test_abre_na_primeira_loja_com_os_itens_dela(self):
        janela = self.abrir()
        self.assertEqual(janela.kit_atual(), 1)
        self.assertEqual(self.linhas(janela), [('Camiseta', '3'), ('Calça', '2')])

    def test_cada_linha_guarda_o_id_do_item(self):
        janela = self.abrir()
        self.assertEqual(janela.lista.get_children(), ('1', '2'))

    def test_trocar_de_loja_troca_a_lista_sem_repetir(self):
        janela = self.abrir()
        self.escolher(janela, 2)
        self.escolher(janela, 1)
        self.assertEqual(self.linhas(janela), [('Camiseta', '3'), ('Calça', '2')])
        self.assertEqual(self.pedidos, [1, 2, 1])

    def test_botao_adicionar_espera_funcao(self):
        janela = self.abrir()
        self.assertEqual(janela.adicionar.cget('state'), 'disabled')

    def test_status_plural_e_singular(self):
        janela = self.abrir()
        self.assertEqual(janela.status.cget('text'), '2 itens · 5 unidades')
        self.escolher(janela, 2)
        self.assertEqual(janela.status.cget('text'), '1 item · 5 unidades')

    def test_sem_lojas_status_avisa_e_lista_vazia(self):
        janela = self.abrir(lojas=[], itens={})
        self.assertEqual(janela.status.cget('text'), 'Nenhuma loja cadastrada.')
        self.assertEqual(self.linhas(janela), [])
        self.assertEqual(self.pedidos, [])

    def test_confirmar_mostra_erro_nome_vazio(self):
        janela = self.abrir()
        janela.quantidade.insert(0, '2')
        janela.confirmar()
        self.assertIn('vazio', janela.erro_nome.cget('text').lower())

    def test_confirmar_mostra_erro_quantidade_invalida(self):
        janela = self.abrir()
        janela.nome.insert(0, 'Camiseta')
        janela.quantidade.insert(0, 'abc')
        janela.confirmar()
        self.assertNotEqual(janela.erro_quantidade.cget('text'), '')

    def test_confirmar_mostra_dois_erros_ao_mesmo_tempo(self):
        janela = self.abrir()
        janela.confirmar()
        self.assertNotEqual(janela.erro_nome.cget('text'), '')
        self.assertNotEqual(janela.erro_quantidade.cget('text'), '')

    def test_confirmar_chama_adicionar_e_limpa_campos(self):
        adicionados = []

        def adicionar(loja_id, nome, quantidade):
            adicionados.append((loja_id, nome, quantidade))

        janela = self.abrir(adicionar=adicionar)
        janela.nome.insert(0, 'Bermuda')
        janela.quantidade.insert(0, '4')
        janela.confirmar()
        self.assertEqual(adicionados, [(1, 'Bermuda', 4)])
        self.assertEqual(janela.nome.get(), '')
        self.assertEqual(janela.quantidade.get(), '')

    def test_confirmar_mostra_recusa_sem_apagar_campos(self):
        def adicionar(loja_id, nome, quantidade):
            raise ValueError('Recusado pelo repositório')

        janela = self.abrir(adicionar=adicionar)
        janela.nome.insert(0, 'Bermuda')
        janela.quantidade.insert(0, '4')
        janela.confirmar()
        self.assertNotEqual(janela.aviso.cget('text'), '')
        self.assertEqual(janela.nome.get(), 'Bermuda')
        self.assertEqual(janela.quantidade.get(), '4')

    # Complete: o status diz '2 itens · 5 unidades' na loja 1 e '1 item · 5 unidades' na loja 2.

    # Complete: com a janela em 640x380 e depois em 1100x700, a lista fica bem mais larga e bem mais alta.

    # Complete: sem lojas, o status diz Nenhuma loja cadastrada., a lista fica vazia e listar_itens nem é chamada.
