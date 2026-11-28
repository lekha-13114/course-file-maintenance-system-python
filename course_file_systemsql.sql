-- MySQL dump 10.13  Distrib 8.0.46, for Win64 (x86_64)
--
-- Host: localhost    Database: course_file_system
-- ------------------------------------------------------
-- Server version	8.0.46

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
-- Table structure for table `courses`
--

DROP TABLE IF EXISTS `courses`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `courses` (
  `course_id` int NOT NULL AUTO_INCREMENT,
  `course_name` varchar(100) NOT NULL,
  `course_code` varchar(20) NOT NULL,
  `department` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`course_id`),
  UNIQUE KEY `course_code` (`course_code`)
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `courses`
--

LOCK TABLES `courses` WRITE;
/*!40000 ALTER TABLE `courses` DISABLE KEYS */;
INSERT INTO `courses` VALUES (1,'Python Programming','CS101','IT'),(6,'Database Management Systems','CS102','IT'),(7,'Web Technology','CS103','CSE'),(8,'Computer Networks','CS104','CSE');
/*!40000 ALTER TABLE `courses` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `required_files`
--

DROP TABLE IF EXISTS `required_files`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `required_files` (
  `file_id` int NOT NULL AUTO_INCREMENT,
  `course_id` int NOT NULL,
  `file_name` varchar(255) NOT NULL,
  `file_type` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`file_id`),
  UNIQUE KEY `unique_course_file` (`course_id`,`file_name`),
  CONSTRAINT `required_files_ibfk_1` FOREIGN KEY (`course_id`) REFERENCES `courses` (`course_id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=43 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `required_files`
--

LOCK TABLES `required_files` WRITE;
/*!40000 ALTER TABLE `required_files` DISABLE KEYS */;
INSERT INTO `required_files` VALUES (1,1,'Syllabus.pdf','PDF'),(2,1,'Lesson_Plan.pdf','PDF'),(3,1,'Notes.pdf','PDF'),(4,1,'Question_Bank.pdf','PDF'),(5,1,'Attendance.xlsx','Excel'),(25,1,'Lecture_Notes.pdf','PDF'),(26,1,'Assignment.pdf','PDF'),(27,6,'Syllabus.pdf','PDF'),(28,6,'Lesson_Plan.pdf','PDF'),(29,6,'Lecture_Notes.pdf','PDF'),(30,6,'Lab_Manual.pdf','PDF'),(31,6,'Question_Bank.pdf','PDF'),(32,7,'Syllabus.pdf','PDF'),(33,7,'Lesson_Plan.pdf','PDF'),(34,7,'Lecture_Notes.pdf','PDF'),(35,7,'Project_Guidelines.pdf','PDF'),(36,7,'Question_Bank.pdf','PDF'),(37,8,'Syllabus.pdf','PDF'),(38,8,'Lesson_Plan.pdf','PDF'),(39,8,'Lecture_Notes.pdf','PDF'),(40,8,'Lab_Manual.pdf','PDF'),(41,8,'Question_Bank.pdf','PDF');
/*!40000 ALTER TABLE `required_files` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-11-28 12:56:28
