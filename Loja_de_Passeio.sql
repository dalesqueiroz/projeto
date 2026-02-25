CREATE DATABASE  IF NOT EXISTS `Loja_de_Passeio` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;
USE `Loja_de_Passeio`;
-- MySQL dump 10.13  Distrib 8.0.42, for Linux (x86_64)
--
-- Host: 127.0.0.1    Database: Loja_de_Passeio
-- ------------------------------------------------------
-- Server version	8.0.42

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Dumping data for table `Cliente`
--

LOCK TABLES `Cliente` WRITE;
/*!40000 ALTER TABLE `Cliente` DISABLE KEYS */;
/*!40000 ALTER TABLE `Cliente` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `Estoque`
--

LOCK TABLES `Estoque` WRITE;
/*!40000 ALTER TABLE `Estoque` DISABLE KEYS */;
INSERT INTO `Estoque` VALUES (1);
/*!40000 ALTER TABLE `Estoque` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `Funcionario`
--

LOCK TABLES `Funcionario` WRITE;
/*!40000 ALTER TABLE `Funcionario` DISABLE KEYS */;
/*!40000 ALTER TABLE `Funcionario` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `Gerente`
--

LOCK TABLES `Gerente` WRITE;
/*!40000 ALTER TABLE `Gerente` DISABLE KEYS */;
/*!40000 ALTER TABLE `Gerente` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `Loja`
--

LOCK TABLES `Loja` WRITE;
/*!40000 ALTER TABLE `Loja` DISABLE KEYS */;
INSERT INTO `Loja` VALUES (1,1,1500);
/*!40000 ALTER TABLE `Loja` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `Loja_Cliente`
--

LOCK TABLES `Loja_Cliente` WRITE;
/*!40000 ALTER TABLE `Loja_Cliente` DISABLE KEYS */;
/*!40000 ALTER TABLE `Loja_Cliente` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `Loja_Funcionario`
--

LOCK TABLES `Loja_Funcionario` WRITE;
/*!40000 ALTER TABLE `Loja_Funcionario` DISABLE KEYS */;
/*!40000 ALTER TABLE `Loja_Funcionario` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `Loja_Gerente`
--

LOCK TABLES `Loja_Gerente` WRITE;
/*!40000 ALTER TABLE `Loja_Gerente` DISABLE KEYS */;
/*!40000 ALTER TABLE `Loja_Gerente` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `Loja_Venda`
--

LOCK TABLES `Loja_Venda` WRITE;
/*!40000 ALTER TABLE `Loja_Venda` DISABLE KEYS */;
/*!40000 ALTER TABLE `Loja_Venda` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `Passeio`
--

LOCK TABLES `Passeio` WRITE;
/*!40000 ALTER TABLE `Passeio` DISABLE KEYS */;
/*!40000 ALTER TABLE `Passeio` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `Passeio_Estoque`
--

LOCK TABLES `Passeio_Estoque` WRITE;
/*!40000 ALTER TABLE `Passeio_Estoque` DISABLE KEYS */;
/*!40000 ALTER TABLE `Passeio_Estoque` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `Pessoa`
--

LOCK TABLES `Pessoa` WRITE;
/*!40000 ALTER TABLE `Pessoa` DISABLE KEYS */;
/*!40000 ALTER TABLE `Pessoa` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `Venda`
--

LOCK TABLES `Venda` WRITE;
/*!40000 ALTER TABLE `Venda` DISABLE KEYS */;
/*!40000 ALTER TABLE `Venda` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-02-24 23:26:20
