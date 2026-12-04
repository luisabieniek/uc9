PRAGMA foreign_keys = ON;
PRAGMA foreign_keys;

-- Contagem antes.
SELECT COUNT(*) AS total_antes
FROM Produto;

-- Tentativa de produto em loja inexistente.
INSERT INTO Produto (id_produto, id_loja, nome, quantidade, preco, descricao)
VALUES (4, 999, 'Vestido', 2, 60.00, 'Vestido floral');

-- Contagem depois.
SELECT COUNT(*) AS total_depois
FROM Produto;