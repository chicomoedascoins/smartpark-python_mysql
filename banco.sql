-- --------------------------------------------------------
-- Anfitrião:                   127.0.0.1
-- Versão do servidor:          26.10.0 - MySQL Community Server - GPL
-- SO do servidor:               macos15
-- HeidiSQL Versão:             12.22.1.841
-- --------------------------------------------------------

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET NAMES utf8 */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;


-- A despejar estrutura da base de dados para smartpark
CREATE DATABASE IF NOT EXISTS `smartpark` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;
USE `smartpark`;

-- A despejar estrutura para tabela smartpark.estado
CREATE TABLE IF NOT EXISTS `estado` (
  `id` tinyint unsigned NOT NULL,
  `vagas_ocupadas` int unsigned NOT NULL DEFAULT '0',
  `total_entradas` int unsigned NOT NULL DEFAULT '0',
  `total_saidas` int unsigned NOT NULL DEFAULT '0',
  `faturamento` decimal(10,2) NOT NULL DEFAULT '0.00',
  PRIMARY KEY (`id`),
  CONSTRAINT `chk_capacidade` CHECK ((`vagas_ocupadas` <= 20))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- A despejar dados para tabela smartpark.estado: ~1 rows (aproximadamente)
INSERT INTO `estado` (`id`, `vagas_ocupadas`, `total_entradas`, `total_saidas`, `faturamento`) VALUES
	(1, 0, 0, 0, 0.00);

-- A despejar estrutura para tabela smartpark.movimentacoes
CREATE TABLE IF NOT EXISTS `movimentacoes` (
  `id` int unsigned NOT NULL AUTO_INCREMENT,
  `tipo` enum('ENTRADA','SAIDA') NOT NULL,
  `horas` int unsigned DEFAULT NULL,
  `valor` decimal(10,2) NOT NULL DEFAULT '0.00',
  `data_hora` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=48 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- A despejar dados para tabela smartpark.movimentacoes: ~0 rows (aproximadamente)

/*!40103 SET TIME_ZONE=IFNULL(@OLD_TIME_ZONE, 'system') */;
/*!40101 SET SQL_MODE=IFNULL(@OLD_SQL_MODE, '') */;
/*!40014 SET FOREIGN_KEY_CHECKS=IFNULL(@OLD_FOREIGN_KEY_CHECKS, 1) */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40111 SET SQL_NOTES=IFNULL(@OLD_SQL_NOTES, 1) */;
