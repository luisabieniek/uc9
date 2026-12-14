## Transferência entre kits

### Regras

- **Tudo ou nada** — retirar da origem e entregar ao destino acontecem na mesma transação. Se qualquer etapa falhar (loja inexistente, saldo insuficiente, deadlock), o banco volta ao estado anterior e nenhuma unidade some.
- **Histórico obrigatório** — cada transferência bem-sucedida grava uma linha em `movimentacao` com `origem_id`, `destino_id`, `quantidade` e `momento`. A contagem de movimentações novas deve ser igual ao número de transferências feitas.
- **Sem DDL dentro de transação** — comandos de estrutura (`CREATE TABLE`, `ALTER TABLE`) não podem aparecer dentro de um bloco transacional. O esquema é criado uma única vez, antes de qualquer operação.

### Atualizar um banco kits da A09

Se o banco já existe da A09 (sem a tabela `movimentacao`), rode a migração:

```bash
docker exec -i mysql-uc9 mysql -u root -proot uc9 < sql/migracao_a10.sql
```

Para criar o banco do zero (apaga e recria tudo):

```bash
docker exec -i mysql-uc9 mysql -u root -proot uc9 < sql/esquema.sql
```

Crie o `banco.ini` na raiz da `aula10/` (não vai pro git):

```ini
[mysql]
host = localhost
port = 3306
user = root
password = root
database = uc9
```

### O que transferir e em_transacao garantem

- `transferir(con, id_produto, loja_destino, quantidade)` — dentro de uma conexão aberta:
  - Trava o produto de origem com `FOR UPDATE` (evita leitura suja em concorrência)
  - Levanta `LookupError` se o produto ou a loja de destino não existir
  - Levanta `QuantidadeInvalida` se o saldo for insuficiente
  - Soma ao produto de mesmo nome no destino, ou cria um novo
  - Grava a movimentação

- `em_transacao(operacao, config, tentativas=3)` — envolve a operação numa transação completa:
  - Faz `commit` se terminar bem
  - Faz `rollback` e deixa o erro seguir em qualquer falha
  - Retenta automaticamente até 3 vezes em caso de deadlock (errno 1213)
  - Usa uma conexão nova a cada tentativa

### Como conferir

**Rodar os testes:**
```bash
python -m unittest discover -s tests -v
```
Resultado esperado: 4 testes, todos `ok`.

**Verificar transferências concorrentes:**
```bash
python verificar_transferencias.py
```
Resultado esperado:
```
Cabos antes: 20
Transferências feitas: 10
Transferências com erro: 0
Cabos depois: 20
Movimentações novas: 10
Total confere
```

Com `tentativas=1`, deadlocks não são retentados e alguns erros aparecem, mas o total continua conferindo:
```bash
python verificar_transferencias.py 1
```
Resultado esperado: `Transferências com erro: N > 0`, `Cabos depois: 20`, `Total confere`.

**Transferir via terminal:**
```bash
# Loja de destino inexistente — item 1 continua intacto
python transferir.py 1 9 1
# Recusado: Loja 9 não encontrada.

# Saldo insuficiente
python transferir.py 2 2 3
# Recusado: Saldo insuficiente.

# Transferência válida — cria Notebook na loja 2
python transferir.py 2 2 2
# Transferido para o produto N.

# Argumento inválido — mostra o uso
python transferir.py 1 dois 1
# Uso: python transferir.py ITEM_ID LOJA_DESTINO QUANTIDADE
```
