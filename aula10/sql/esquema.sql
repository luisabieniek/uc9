DROP TABLE IF EXISTS movimentacao;
DROP TABLE IF EXISTS Produto;
DROP TABLE IF EXISTS Loja;

-- Tabela Loja: id e nome.
CREATE TABLE Loja (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL
);

-- Tabela Produto: id, ligação com a loja, nome, quantidade, preço e descrição.
CREATE TABLE Produto (
    id_produto INT AUTO_INCREMENT PRIMARY KEY,
    id_loja INT NOT NULL,
    nome VARCHAR(100) NOT NULL,
    quantidade INT NOT NULL CHECK (quantidade >= 0),
    preco DECIMAL(10, 2) NOT NULL,
    descricao VARCHAR(255) NOT NULL,
    FOREIGN KEY (id_loja) REFERENCES Loja(id)
);

-- Tabela movimentacao: histórico de transferências entre produtos.
CREATE TABLE movimentacao (
    id INT AUTO_INCREMENT PRIMARY KEY,
    origem_id INT NOT NULL,
    destino_id INT NOT NULL,
    quantidade INT NOT NULL,
    momento TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_movimentacao_quantidade CHECK (quantidade > 0)
);