## Conexão com o banco

### Onde fica o banco

O banco `loja.db` fica na raiz da `aula7/`, localizado via `caminho_banco()` usando `Path(__file__)` — independente de onde o script é executado.

### O que conexao_banco garante
- Abre a conexão com o banco existente (recusa criar banco novo)
- Liga as chaves estrangeiras via `PRAGMA foreign_keys = ON`
- Faz `commit` ao sair do bloco sem erros
- Faz `rollback` se ocorrer qualquer exceção
- Fecha a conexão sempre, com ou sem erro

### Exemplo de uso
```python
from loja.banco import conexao_banco, caminho_banco

with conexao_banco(caminho_banco()) as con:
    con.execute("INSERT INTO Produto (id_loja, nome, quantidade, preco, descricao) VALUES (1, 'Camiseta', 3, 50.00, 'Camiseta algodão')")
```

### Como conferir

Criar o banco a partir dos scripts SQL:
```bash
python -c "import sqlite3; from pathlib import Path; raiz = Path('aula7'); con = sqlite3.connect(raiz / 'loja.db'); [con.executescript((raiz / 'sql' / s).read_text(encoding='utf-8')) for s in ('esquema.sql', 'dados.sql')]; con.close()"
```

Rodar os testes:
```bash
python -m unittest discover -s tests -v
```

Rodar o script de lote:
```bash
python cadastrar_lote.py
```