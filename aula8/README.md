## Banco MySQL

### Requisitos

- Docker instalado e rodando
- Python com `mysql-connector-python` instalado (`pip install -r requirements.txt`)

### Preparar o banco (uma vez por máquina)

Subir o container:
```bash
docker run -d --name mysql-uc9 -e MYSQL_ROOT_PASSWORD=root -e MYSQL_DATABASE=uc9 -p 3306:3306 mysql:8.0
```
cd aula8
'''
docker ps
'''
docker exec -it mysql-uc9 mysql -u root -p

Criar as tabelas:
```bash
docker exec -i mysql-uc9 mysql -u root -proot uc9 < sql/esquema.sql
```

Criar o `banco.ini` na raiz da aula8 (não vai pro git):
```ini
[mysql]
host = localhost
port = 3306
user = root
password = root
database = uc9
```

### Como o código usa o banco

- `loja/banco.py` — lê o `banco.ini` com `ler_config()` e expõe `conexao_banco()` como context manager
- `loja/repositorio.py` — funções `inserir_produto`, `buscar_produtos` e `carregar_loja` usando parâmetros `%s` (nunca interpolação de string)
- `buscar.py` — uso via terminal: `python buscar.py ID_LOJA TRECHO`

### Como conferir

Rodar os testes:
```bash
python -m unittest discover -s tests -v
```

Buscar produtos via terminal:
```bash
python buscar.py 1 Camiseta
```
