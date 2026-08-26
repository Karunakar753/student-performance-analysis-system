# Student Performance Analysis System

A SQL and Excel based academic analytics project.

## Objective
Analyze student marks and attendance to identify performance trends, subject strengths, attendance risks, department differences, grades, rankings, and failure patterns.

## Stack
- MySQL
- SQL
- Microsoft Excel
- CSV/Excel data

## Dataset
The project contains a reproducible synthetic dataset:
- 120 students
- 6 subjects
- 6 teachers
- 2,160 marks records (3 exam types per student-subject)
- 720 attendance records

## Run in MySQL
1. Open MySQL Workbench.
2. Run `Database/create_tables.sql`.
3. Run `Database/insert_data.sql`.
4. Run `Queries/analysis_queries.sql`.

## Excel
Open `Reports/Student_Performance_Dashboard.xlsx`.

## Main analysis
- Student ranking
- Subject averages
- Department comparison
- Attendance analysis
- Failure analysis
- Grade distribution
- Pass percentage
- Exam-type comparison
- Above-average students
- Best subject per student

## Project flow
Excel/CSV -> Validation -> MySQL -> SQL analysis -> Excel dashboard

## Important
The dataset is synthetic and created for project/demo purposes. Any accuracy claim should be based on validation tests, not assumed from query execution.
