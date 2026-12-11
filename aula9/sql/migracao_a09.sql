-- A09: ajusta a restrição de quantidade sem apagar os dados.

-- 1. Descobrir o nome do CHECK atual.
SHOW CREATE TABLE Produto\G

-- 2. Remover o CHECK antigo.
ALTER TABLE Produto
DROP CHECK Produto_chk_1;

-- 3. Criar o novo CHECK, aceitando zero e recusando negativos.
ALTER TABLE Produto
ADD CONSTRAINT chk_quantidade
CHECK (quantidade >= 0);

-- 4. Conferir a estrutura atualizada.
SHOW CREATE TABLE Produto\G