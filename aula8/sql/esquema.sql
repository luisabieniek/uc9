DROP TABLE IF EXISTS Produto;
DROP TABLE IF EXISTS Loja;

-- Tabela kit: id e nome.
CREATE TABLE Loja (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL
);

-- Tabela item: id, ligacao com o kit, nome e quantidade positiva.
CREATE TABLE Produto (
    id_produto INT AUTO_INCREMENT PRIMARY KEY,
    id_loja INT NOT NULL,
    nome VARCHAR(100) NOT NULL,
    quantidade INT NOT NULL CHECK (quantidade >= 0),
    preco DECIMAL(10, 12) NOT NULL,
    descricao VARCHAR(255) NOT NULL,
    FOREIGN KEY (id_loja) REFERENCES Loja(id)
);

-- Confira cada item (tabela "Do arquivo ao servidor" e passo 4 do tutorial):
--   [ ] começa apagando as tabelas, item antes de kit: DROP TABLE IF EXISTS
--   [ ] sem PRAGMA: no MySQL ele é erro de sintaxe
--   [ ] INT AUTO_INCREMENT PRIMARY KEY no lugar de INTEGER PRIMARY KEY
--   [ ] VARCHAR(n) no lugar de TEXT
--   [ ] o CHECK da quantidade continua
--   [ ] a chave estrangeira está na cláusula FOREIGN KEY (...) REFERENCES ..., no fim da tabela
