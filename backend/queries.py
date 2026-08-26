TOP_STUDENTS_QUERY = """
SELECT
    s.student_id,
    s.name,
    s.department,
    ROUND(AVG(m.marks), 2) AS average_marks
FROM Students s
JOIN Marks m
    ON s.student_id = m.student_id
GROUP BY
    s.student_id,
    s.name,
    s.department
ORDER BY average_marks DESC
LIMIT 10;
"""


STUDENT_PERFORMANCE_QUERY = """
SELECT
    s.student_id,
    s.name,
    s.department,
    sub.subject_name,
    ROUND(AVG(m.marks), 2) AS average_marks
FROM Students s
JOIN Marks m
    ON s.student_id = m.student_id
JOIN Subjects sub
    ON sub.subject_id = m.subject_id
WHERE s.student_id = %s
GROUP BY
    s.student_id,
    s.name,
    s.department,
    sub.subject_name
ORDER BY average_marks DESC;
"""


SUBJECT_PERFORMANCE_QUERY = """
SELECT
    sub.subject_name,
    ROUND(AVG(m.marks), 2) AS average_marks
FROM Subjects sub
JOIN Marks m
    ON sub.subject_id = m.subject_id
GROUP BY
    sub.subject_id,
    sub.subject_name
ORDER BY average_marks DESC;
"""


DEPARTMENT_PERFORMANCE_QUERY = """
SELECT
    s.department,
    ROUND(AVG(m.marks), 2) AS average_marks
FROM Students s
JOIN Marks m
    ON s.student_id = m.student_id
GROUP BY s.department
ORDER BY average_marks DESC;
"""


LOW_ATTENDANCE_QUERY = """
SELECT
    s.student_id,
    s.name,
    s.department,
    sub.subject_name,
    a.attendance_percentage
FROM Students s
JOIN Attendance a
    ON s.student_id = a.student_id
JOIN Subjects sub
    ON a.subject_id = sub.subject_id
WHERE a.attendance_percentage < 75
ORDER BY a.attendance_percentage ASC;
"""


DASHBOARD_KPI_QUERY = """
SELECT
    (SELECT COUNT(*) FROM Students) AS total_students,
    (SELECT ROUND(AVG(marks), 2) FROM Marks) AS average_marks,
    (SELECT MAX(marks) FROM Marks) AS highest_marks,
    (SELECT MIN(marks) FROM Marks) AS lowest_marks,
    (
        SELECT ROUND(
            100.0 * SUM(CASE WHEN marks >= 40 THEN 1 ELSE 0 END)
            / COUNT(*),
            2
        )
        FROM Marks
    ) AS pass_percentage,
    (
        SELECT ROUND(AVG(attendance_percentage), 2)
        FROM Attendance
    ) AS average_attendance;
"""