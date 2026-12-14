"""Dois técnicos trocam Cabos entre as lojas ao mesmo tempo, em sentidos opostos: nenhum Cabo some nem aparece."""
import threading

from loja.banco import conexao_banco, em_transacao
from loja.repositorio import transferir

CABO_LOJA_1, CABO_LOJA_2 = 1, 3
VEZES = 5


def consultar(sql):
    with conexao_banco() as con:
        cur = con.cursor()
        cur.execute(sql)
        return int(cur.fetchone()[0]) #type:ignore


def main(tentativas=3):
    # 1. Põe 10 nos dois Cabos e mostra a soma antes
    with conexao_banco() as con:
        cur = con.cursor()
        cur.execute("UPDATE Produto SET quantidade = 10 WHERE id_produto IN (%s, %s)", (CABO_LOJA_1, CABO_LOJA_2))

    soma_antes = consultar(f"SELECT SUM(quantidade) FROM Produto WHERE id_produto IN ({CABO_LOJA_1}, {CABO_LOJA_2})")
    mov_antes  = consultar("SELECT COUNT(*) FROM movimentacao")
    print(f"Cabos antes: {soma_antes}")

    # 2. Dois técnicos em sentidos opostos
    largada   = threading.Barrier(2)
    feitas    = []
    com_erro  = []
    lock      = threading.Lock()

    def tecnico(origem, destino):
        largada.wait()
        for _ in range(VEZES):
            try:
                em_transacao(lambda con: transferir(con, origem, destino, 1), tentativas=tentativas)
                with lock:
                    feitas.append(1)
            except Exception:
                with lock:
                    com_erro.append(1)

    t1 = threading.Thread(target=tecnico, args=(CABO_LOJA_1, 2))
    t2 = threading.Thread(target=tecnico, args=(CABO_LOJA_2, 1))
    t1.start()
    t2.start()
    t1.join()
    t2.join()

    # 3. Resultados
    soma_depois = consultar(f"SELECT SUM(quantidade) FROM Produto WHERE id_produto IN ({CABO_LOJA_1}, {CABO_LOJA_2})")
    mov_novas   = consultar("SELECT COUNT(*) FROM movimentacao") - mov_antes

    print(f"Transferências feitas: {len(feitas)}")
    print(f"Transferências com erro: {len(com_erro)}")
    print(f"Cabos depois: {soma_depois}")
    print(f"Movimentações novas: {mov_novas}")

    # 4. Conferência
    if soma_depois == soma_antes and mov_novas == len(feitas):
        print("Total confere")
    else:
        print("ERRO: o estoque não fecha")


if __name__ == '__main__':
    import sys
    t = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    main(tentativas=t)
