USE student_performance;

-- 01. Student marks with subject names
SELECT s.student_id, s.name, s.department, sub.subject_name, m.exam_type, m.marks
FROM Students s
JOIN Marks m ON s.student_id = m.student_id
JOIN Subjects sub ON sub.subject_id = m.subject_id
ORDER BY s.student_id, sub.subject_id, m.exam_type;

-- 02. Average marks per student
SELECT s.student_id, s.name, ROUND(AVG(m.marks),2) AS average_marks
FROM Students s
JOIN Marks m ON s.student_id = m.student_id
GROUP BY s.student_id, s.name
ORDER BY average_marks DESC;

-- 03. Top 10 students
SELECT s.student_id, s.name, s.department, ROUND(AVG(m.marks),2) AS average_marks
FROM Students s
JOIN Marks m ON s.student_id = m.student_id
GROUP BY s.student_id, s.name, s.department
ORDER BY average_marks DESC
LIMIT 10;

-- 04. Subject-wise average
SELECT sub.subject_id, sub.subject_name, ROUND(AVG(m.marks),2) AS average_marks
FROM Subjects sub
JOIN Marks m ON sub.subject_id = m.subject_id
GROUP BY sub.subject_id, sub.subject_name
ORDER BY average_marks DESC;

-- 05. Department-wise average
SELECT s.department, ROUND(AVG(m.marks),2) AS average_marks
FROM Students s
JOIN Marks m ON s.student_id = m.student_id
GROUP BY s.department
ORDER BY average_marks DESC;

-- 06. Semester-wise average
SELECT semester, ROUND(AVG(m.marks),2) AS average_marks
FROM Students s
JOIN Marks m ON s.student_id = m.student_id
GROUP BY semester;

-- 07. Low attendance students
SELECT s.student_id, s.name, sub.subject_name, a.attendance_percentage
FROM Students s
JOIN Attendance a ON s.student_id = a.student_id
JOIN Subjects sub ON sub.subject_id = a.subject_id
WHERE a.attendance_percentage < 75
ORDER BY a.attendance_percentage;

-- 08. Attendance and average marks by student
SELECT s.student_id, s.name,
       ROUND(AVG(DISTINCT a.attendance_percentage),2) AS avg_attendance,
       ROUND(AVG(m.marks),2) AS avg_marks
FROM Students s
JOIN Attendance a ON s.student_id = a.student_id
JOIN Marks m ON s.student_id = m.student_id AND a.subject_id = m.subject_id
GROUP BY s.student_id, s.name;

-- 09. Students scoring above overall average
SELECT s.student_id, s.name, m.marks
FROM Students s
JOIN Marks m ON s.student_id = m.student_id
WHERE m.marks > (SELECT AVG(m2.marks) FROM Marks m2)
ORDER BY m.marks DESC;

-- 10. Subject failure percentage
SELECT sub.subject_name,
       ROUND(100.0 * SUM(CASE WHEN m.marks < 40 THEN 1 ELSE 0 END) / COUNT(*),2)
       AS failure_percentage
FROM Subjects sub
JOIN Marks m ON sub.subject_id = m.subject_id
GROUP BY sub.subject_id, sub.subject_name
ORDER BY failure_percentage DESC;

-- 11. Grade distribution
SELECT
CASE
    WHEN marks >= 90 THEN 'A+'
    WHEN marks >= 80 THEN 'A'
    WHEN marks >= 70 THEN 'B'
    WHEN marks >= 60 THEN 'C'
    WHEN marks >= 50 THEN 'D'
    WHEN marks >= 40 THEN 'E'
    ELSE 'F'
END AS grade,
COUNT(*) AS count_of_records
FROM Marks
GROUP BY grade
ORDER BY FIELD(grade,'A+','A','B','C','D','E','F');

-- 12. Highest and lowest marks
SELECT MAX(marks) AS highest_marks, MIN(marks) AS lowest_marks, ROUND(AVG(marks),2) AS overall_average
FROM Marks;

-- 13. Pass percentage
SELECT ROUND(100.0 * SUM(CASE WHEN marks >= 40 THEN 1 ELSE 0 END) / COUNT(*),2) AS pass_percentage
FROM Marks;

-- 14. Student rank using window function
SELECT student_id, name, department, average_marks,
       DENSE_RANK() OVER (ORDER BY average_marks DESC) AS student_rank
FROM (
    SELECT s.student_id, s.name, s.department, AVG(m.marks) AS average_marks
    FROM Students s JOIN Marks m ON s.student_id=m.student_id
    GROUP BY s.student_id, s.name, s.department
) x;

-- 15. Best subject for each student
WITH subject_avg AS (
    SELECT s.student_id, s.name, sub.subject_name, AVG(m.marks) AS avg_marks
    FROM Students s
    JOIN Marks m ON s.student_id=m.student_id
    JOIN Subjects sub ON sub.subject_id=m.subject_id
    GROUP BY s.student_id, s.name, sub.subject_name
),
ranked AS (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY student_id ORDER BY avg_marks DESC) AS rn
    FROM subject_avg
)
SELECT student_id, name, subject_name, ROUND(avg_marks,2) AS avg_marks
FROM ranked
WHERE rn=1;

-- 16. Students with attendance below 75 and marks below 40
SELECT s.student_id, s.name, sub.subject_name,
       a.attendance_percentage, m.marks
FROM Students s
JOIN Attendance a ON s.student_id=a.student_id
JOIN Marks m ON m.student_id=a.student_id AND m.subject_id=a.subject_id
JOIN Subjects sub ON sub.subject_id=a.subject_id
WHERE a.attendance_percentage < 75 AND m.marks < 40;

-- 17. Exam-type performance
SELECT exam_type, ROUND(AVG(marks),2) AS average_marks
FROM Marks
GROUP BY exam_type
ORDER BY average_marks DESC;

-- 18. Department and subject comparison
SELECT s.department, sub.subject_name, ROUND(AVG(m.marks),2) AS average_marks
FROM Students s
JOIN Marks m ON s.student_id=m.student_id
JOIN Subjects sub ON sub.subject_id=m.subject_id
GROUP BY s.department, sub.subject_name
ORDER BY s.department, average_marks DESC;

-- 19. Student performance view
CREATE OR REPLACE VIEW Student_Report AS
SELECT s.student_id, s.name, s.department, s.semester,
       ROUND(AVG(m.marks),2) AS average_marks,
       ROUND(AVG(a.attendance_percentage),2) AS average_attendance
FROM Students s
JOIN Marks m ON s.student_id=m.student_id
JOIN Attendance a ON s.student_id=a.student_id AND m.subject_id=a.subject_id
GROUP BY s.student_id, s.name, s.department, s.semester;

-- 20. Dashboard KPI view
CREATE OR REPLACE VIEW Dashboard_KPIs AS
SELECT
    (SELECT COUNT(*) FROM Students) AS total_students,
    (SELECT ROUND(AVG(marks),2) FROM Marks) AS average_marks,
    (SELECT MAX(marks) FROM Marks) AS highest_marks,
    (SELECT MIN(marks) FROM Marks) AS lowest_marks,
    (SELECT ROUND(100.0*SUM(CASE WHEN marks>=40 THEN 1 ELSE 0 END)/COUNT(*),2) FROM Marks) AS pass_percentage,
    (SELECT ROUND(AVG(attendance_percentage),2) FROM Attendance) AS average_attendance;
