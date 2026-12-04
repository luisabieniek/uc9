## Banco de dados (A06)

### Requisitos
* Criar as tabelas Loja e Produto.
* Definir chaves primárias e estrangeiras.
* Inserir, consultar, alterar e excluir dados.
* Garantir a integridade referencial.

### Ordem de execucao (na raiz do projeto)
1. Na pasta da aula6 executar :  Get-Content esquema.sql -Raw | python -m sqlite3 loja.db
2. Inserir dados: Get-Content dados.sql -Raw | python -m sqlite3 loja.db
3. Executar consultas, UPDATE e DELETE: Get-Content operacoes.sql -Raw | python -m sqlite3 loja.db
4. Tetsar integridade: Get-Content integridade.sql -Raw | python -m sqlite3 loja.db

### Resultados esperados
1.
 sqlite3 shell, running on SQLite version 3.45.3
Connected to 'loja.db'

Each command will be run using execute() on the cursor.
Type ".help" for more information; type ".quit" or CTRL-Z to quit.
sqlite> sqlite> (1,)
sqlite>     ...     ...     ...     ...     ... sqlite>     ...     ...     ...     ...     ...     ...     ...     ...     ...     ... sqlite> 

2. 
 sqlite3 shell, running on SQLite version 3.45.3
Connected to 'loja.db'

Each command will be run using execute() on the cursor.
Type ".help" for more information; type ".quit" or CTRL-Z to quit.
sqlite> sqlite>     ...     ...     ...     ... sqlite>     ...     ...     ...     ...     ... sqlite>     ... 

3. 
sqlite3 shell, running on SQLite version 3.45.3
Connected to 'loja.db'
Each command will be run using execute() on the cursor.
Type ".help" for more information; type ".quit" or CTRL-Z to quit.
sqlite> sqlite>     ...     ...     ...     ...     ... (1, 1, 'Camiseta', 5, 35, 'Camiseta de algod??o')
(2, 2, 'Camiseta', 3, 45, 'Camiseta estampada vintage')
sqlite>     ...     ...     ...     ...     ...     ...     ... ('Camiseta', 'Graffita', 5, 35)
('Camiseta', 'Brech?? Vintage', 3, 45)
('Cal??a', 'Graffita', 2, 80)
sqlite>     ...     ...     ...     ... (1, 1, 'Camiseta', 5, 35, 'Camiseta de algod??o')
sqlite>     ...     ...     ... sqlite>     ...     ...     ... (1, 1, 'Camiseta', 8, 35, 'Camiseta de algod??o')
sqlite>     ...     ...     ...     ... (3, 1, 'Cal??a', 2, 80, 'Cal??a jeans customizada')
sqlite>     ...     ... sqlite>     ...     ...     ... sqlite>

4. 
sqlite3 shell, running on SQLite version 3.45.3
Connected to 'loja.db'

Each command will be run using execute() on the cursor.
Type ".help" for more information; type ".quit" or CTRL-Z to quit.
sqlite> sqlite> (1,)
sqlite>     ...     ...     ... (2,)
sqlite>     ...     ...     ... IntegrityError (SQLITE_CONSTRAINT_FOREIGNKEY): FOREIGN KEY constraint failed
sqlite>     ...     ...     ... (2,)
sqlite>


### Evidencias
- Linha alterada: produto de ID 1 (Camiseta), quantidade alterada de 5 para 8.
- Linha removida: produto de ID 3 (Calça).
- Linha intacta: produto de ID 2 (Camiseta), mantendo a quantidade 3.
- Teste de integridade: tentativa de cadastrar um produto na loja de ID 999 rejeitada pela chave estrangeira. A contagem permanece em 2 produtos antes e depois da tentativa.
