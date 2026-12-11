-- Duas lojas fictícias.
INSERT INTO Loja (id, nome) VALUES
(1, 'Graffita'),
(2, 'Brechó Vintage');

-- Três produtos: uma Camiseta em cada loja.
INSERT INTO Produto (id_produto, id_loja, nome, quantidade, preco, descricao) VALUES
(1, 1, 'Camiseta', 3, 50.00, 'Camiseta algodão'),
(2, 1, 'Calça', 2, 80.00, 'Calça jeans'),
(3, 2, 'Camiseta', 5, 45.00, 'Camiseta vintage');
