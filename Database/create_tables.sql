-- Student Performance Analysis System
DROP DATABASE IF EXISTS student_performance;
CREATE DATABASE student_performance;
USE student_performance;

CREATE TABLE Students (
    student_id INT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    gender VARCHAR(10),
    department VARCHAR(50) NOT NULL,
    semester INT NOT NULL,
    dob DATE
);

CREATE TABLE Subjects (
    subject_id INT PRIMARY KEY,
    subject_name VARCHAR(100) NOT NULL,
    credits INT NOT NULL
);

CREATE TABLE Teachers (
    teacher_id INT PRIMARY KEY,
    teacher_name VARCHAR(100) NOT NULL,
    subject_id INT NOT NULL,
    CONSTRAINT fk_teacher_subject
        FOREIGN KEY (subject_id) REFERENCES Subjects(subject_id)
);

CREATE TABLE Marks (
    mark_id INT PRIMARY KEY,
    student_id INT NOT NULL,
    subject_id INT NOT NULL,
    exam_type VARCHAR(30) NOT NULL,
    marks INT NOT NULL CHECK (marks BETWEEN 0 AND 100),
    CONSTRAINT fk_marks_student
        FOREIGN KEY (student_id) REFERENCES Students(student_id),
    CONSTRAINT fk_marks_subject
        FOREIGN KEY (subject_id) REFERENCES Subjects(subject_id),
    UNIQUE (student_id, subject_id, exam_type)
);

CREATE TABLE Attendance (
    attendance_id INT PRIMARY KEY,
    student_id INT NOT NULL,
    subject_id INT NOT NULL,
    attendance_percentage DECIMAL(5,2) NOT NULL CHECK (attendance_percentage BETWEEN 0 AND 100),
    CONSTRAINT fk_att_student
        FOREIGN KEY (student_id) REFERENCES Students(student_id),
    CONSTRAINT fk_att_subject
        FOREIGN KEY (subject_id) REFERENCES Subjects(subject_id),
    UNIQUE (student_id, subject_id)
);

CREATE INDEX idx_marks_student ON Marks(student_id);
CREATE INDEX idx_marks_subject ON Marks(subject_id);
CREATE INDEX idx_attendance_student ON Attendance(student_id);
