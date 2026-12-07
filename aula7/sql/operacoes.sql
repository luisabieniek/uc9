PRAGMA foreign_keys = ON;

-- 1. Listagem filtrada e ordenada.
SELECT *
FROM Produto
WHERE quantidade >= 3
ORDER BY nome ASC;

-- 2. Item com o nome do produto (juncao).
SELECT Produto.nome AS produto,
       Loja.nome AS loja,
       Produto.quantidade,
       Produto.preco
FROM Produto
INNER JOIN Loja ON Produto.id_loja = Loja.id;

-- 3. Alterar apenas um Cabo: SELECT antes, UPDATE, SELECT depois.
SELECT *
FROM Produto
WHERE id_produto = 1;

UPDATE Produto
SET quantidade = 8
WHERE id_produto = 1;

SELECT *
FROM Produto
WHERE id_produto = 1;

-- 4. Remover um item: SELECT antes, DELETE, SELECT depois.
SELECT *
FROM Produto
WHERE id_produto = 3;

DELETE FROM Produto
WHERE id_produto = 3;

SELECT *
FROM Produto
WHERE id_produto = 3;