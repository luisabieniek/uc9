PRAGMA foreign_keys = ON;

-- Loja sem produtos.
INSERT INTO Loja (id, nome)
VALUES (3, 'Brechó Retrô');

-- Listagem que inclui a loja vazia.
SELECT Loja.nome AS loja,
       Produto.nome AS produto,
       Produto.quantidade
FROM Loja
LEFT JOIN Produto ON Loja.id = Produto.id_loja
ORDER BY Loja.nome ASC;