## Retirada e remoção

### Regras

- Retiradas e remoções são realizadas sempre pelo ID, nunca pelo nome.
- A quantidade retirada deve ser um número inteiro positivo.
- O estoque pode chegar a zero, mas nunca ficar negativo.
- Retiradas maiores que o saldo disponível são recusadas.
- Uma loja com produtos vinculados não pode ser removida.
- IDs inexistentes são recusados.

### Atualizar um banco da A08

Com o Docker funcionando, execute:

```bash
docker cp sql/migracao_a09.sql mysql-uc9:/tmp/migracao_a09.sql
docker exec -it mysql-uc9 mysql -u root -p
```

Dentro do MySQL:

```sql
USE uc9;
SOURCE /tmp/migracao_a09.sql
SHOW CREATE TABLE Produto\G
```

A migração substitui o CHECK antigo por `chk_quantidade`, permitindo estoque igual a zero e recusando valores negativos, sem apagar os dados existentes.

### Como o código garante

- `retirar()`: desconta a quantidade em um único UPDATE, valida o saldo disponível e retorna o novo saldo.
- `remover_produto()`: remove somente o produto com o ID informado.
- `remover_loja()`: impede a remoção de lojas que possuem produtos vinculados.
- `QuantidadeInvalida`: indica quantidade inválida ou saldo insuficiente.
- `LookupError`: indica um ID inexistente.
- `LojaComProdutos`: indica que uma loja ainda possui produtos.

### Como conferir

Execute os testes automatizados utilizando o banco `uc9_teste`:

```bash
python -m unittest discover -s tests -v
```

Resultado esperado:

```text
Ran 11 tests
OK
```

Execute a verificação de concorrência com um ID de produto existente no banco:

```bash
python verificar_concorrencia.py
```

Resultado esperado:

```text
Saldo antes: 2
Retiradas aceitas: 2
Retiradas recusadas: 1
Saldo depois: 0
Estoque confere
```

Para testar o script de estoque, utilize um banco de demonstração preenchido com os registros de `dados.sql`.

| Comando | Resultado esperado |
|---|---|
| `python estoque.py remover 1` | Produto removido. |
| `python estoque.py retirar 2 5` | Recusado: Saldo insuficiente. |
| `python estoque.py remover-loja 1` | Recusado: A loja ainda possui produtos. |
| `python estoque.py remover Camiseta` | Exibe as instruções de uso. |

O uso de IDs evita alterações em produtos com nomes iguais.
O UPDATE atômico garante a consistência do estoque durante retiradas simultâneas.