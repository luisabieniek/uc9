PRAGMA foreign_keys = ON;

-- Duas lojas fictícias.
INSERT INTO Loja (id, nome) VALUES
    (1, 'Graffita'),
    (2, 'Brechó Vintage');

-- Três produtos: uma Camiseta em cada loja.
INSERT INTO Produto (id_produto, id_loja, nome, quantidade, preco, descricao) VALUES
    (1, 1, 'Camiseta', 5, 35.00, 'Camiseta de algodão'),
    (2, 2, 'Camiseta', 3, 45.00, 'Camiseta estampada vintage'),
    (3, 1, 'Calça', 2, 80.00, 'Calça jeans customizada');
