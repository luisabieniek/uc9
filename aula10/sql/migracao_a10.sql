-- sql/mysql/migracao_a10.sql: acrescenta o histórico a um banco kits da A09, sem mexer nos dados.
-- Antes de escrever, responda nos comentários:
-- 1. Que colunas uma linha do histórico precisa para dizer de onde saiu, para onde foi, quanto e quando?
-- 2. Que regra impede uma movimentação de zero ou negativa? Dê nome a ela.
-- 3. O histórico deve ter chave estrangeira para item? O que aconteceria ao remover um item que já foi transferido?
-- Depois escreva o comando, e acrescente a mesma tabela ao sql/mysql/esquema.sql
-- (lembre do DROP TABLE IF EXISTS, na ordem certa).

CREATE TABLE movimentacao (
    id INT AUTO_INCREMENT PRIMARY KEY,
    origem_id INT NOT NULL,
    destino_id INT NOT NULL,
    quantidade INT NOT NULL,
    momento TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_movimentacao_quantidade CHECK (quantidade > 0)
);

-- Conferir a estrutura atualizada.
SHOW CREATE TABLE movimentacao\G