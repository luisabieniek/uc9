# O arquivo fantasma

## Comando que rodei
python -c "import sqlite3; con = sqlite3.connect('loja.db'); print(con.execute('SELECT * FROM Produto').fetchall())"

## Erro
Traceback (most recent call last):
  File "<string>", line 1, in <module>
sqlite3.OperationalError: no such table: Produto

## Arquivo que apareceu (pasta e tamanho)

Name    Length
----    ------
loja.db      0

## Por que caminho_banco() não cria esse arquivo
pq ele calcula o caminho a partir da localização do arquivo banco.py, e não da pasta em que você está executando o comando.

