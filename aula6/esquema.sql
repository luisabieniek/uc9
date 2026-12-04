PRAGMA foreign_keys = ON;
PRAGMA foreign_keys;

-- Tabela kit: id e nome.
CREATE TABLE Loja (
    id INTEGER PRIMARY KEY,
    nome TEXT NOT NULL
);

-- Tabela item: id, ligacao com o kit, nome e quantidade positiva.
CREATE TABLE Produto (
    id_produto INTEGER PRIMARY KEY,
    id_loja INTEGER NOT NULL,
    nome TEXT NOT NULL,
    quantidade INTEGER NOT NULL CHECK (quantidade >= 0),
    preco DECIMAL NOT NULL,
    descricao TEXT NOT NULL,
    FOREIGN KEY (id_loja) REFERENCES Loja(id)
);