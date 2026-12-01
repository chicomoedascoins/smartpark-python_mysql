-- ============================================
-- SmartPark - Banco de dados (FASE 02)
-- Rodar no HeidiSQL: aba Consulta -> colar -> F9
-- ============================================

CREATE DATABASE IF NOT EXISTS smartpark
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_0900_ai_ci;

USE smartpark;

-- --------------------------------------------
-- Tabela ESTADO: guarda os contadores do estacionamento.
-- Tem sempre UMA linha só (id = 1). O Python lê essa linha
-- quando o programa abre e atualiza (UPDATE) a cada operação.
-- Assim os dados não se perdem quando o programa fecha.
-- --------------------------------------------
CREATE TABLE IF NOT EXISTS estado (
  id              TINYINT UNSIGNED NOT NULL,
  vagas_ocupadas  INT UNSIGNED     NOT NULL DEFAULT 0,
  total_entradas  INT UNSIGNED     NOT NULL DEFAULT 0,
  total_saidas    INT UNSIGNED     NOT NULL DEFAULT 0,
  faturamento     DECIMAL(10,2)    NOT NULL DEFAULT 0.00,
  PRIMARY KEY (id),
  -- Proteção extra: o banco recusa ocupação acima da capacidade (20)
  CONSTRAINT chk_capacidade CHECK (vagas_ocupadas <= 20)
);

-- Cria a linha inicial (ocupação 0, faturamento R$ 0,00)
INSERT IGNORE INTO estado (id) VALUES (1);

-- --------------------------------------------
-- Tabela MOVIMENTACOES: histórico de cada entrada e saída.
-- ENTRADA: horas e valor ficam vazios / zero.
-- SAIDA:   guarda as horas de permanência e o valor cobrado.
-- --------------------------------------------
CREATE TABLE IF NOT EXISTS movimentacoes (
  id         INT UNSIGNED NOT NULL AUTO_INCREMENT,
  tipo       ENUM('ENTRADA', 'SAIDA') NOT NULL,
  horas      INT UNSIGNED  NULL,
  valor      DECIMAL(10,2) NOT NULL DEFAULT 0.00,
  data_hora  DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (id)
);

-- Conferir:
-- SELECT * FROM estado;
-- SELECT * FROM movimentacoes;
