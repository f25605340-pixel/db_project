-- Create Database
CREATE DATABASE IF NOT EXISTS PBL;

-- Use Database
USE PBL;

-- Create Student Table
CREATE TABLE Student (
    StudentID INT PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    CGPA DECIMAL(3,2) CHECK (CGPA >= 0 AND CGPA <= 4.00)
);

-- Sample Data
INSERT INTO Student VALUES
(101, 'Ali Ahmed', 3.45),
(102, 'Sara Khan', 3.80),
(103, 'Usman Tariq', 2.95),
(104, 'Ayesha Malik', 3.60),
(105, 'Hamza Raza', 3.20),
(106, 'Fatima Noor', 3.90),
(107, 'Bilal Hassan', 2.75),
(108, 'Hira Javed', 3.50),
(109, 'Zain Ali', 3.10),
(110, 'Mariam Aslam', 3.85),
(111, 'Ahmed Rauf', 2.90),
(112, 'Laiba Iqbal', 3.70),
(113, 'Talha Sheikh', 3.00),
(114, 'Eman Fatima', 3.95),
(115, 'Abdullah Khan', 3.40);

-- View Data
SELECT * FROM Student;
SELECT * FROM Student;
SELECT *
FROM Student
WHERE CGPA > 3.5;
SELECT AVG(CGPA) AS Average_CGPA
FROM Student;
SELECT MAX(CGPA) AS Highest_CGPA
FROM Student;
SELECT MIN(CGPA) AS Lowest_CGPA
FROM Student;
SELECT COUNT(*) AS Total_Students
FROM Student;
UPDATE Student
SET CGPA = 3.75
WHERE StudentID = 101;
DELETE FROM Student
WHERE StudentID = 115;
