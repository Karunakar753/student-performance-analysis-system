import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="system123",
    database="student_performance"
)

cursor = connection.cursor()

query = """
SELECT
    s.student_id,
    s.name,
    s.department,
    ROUND(AVG(m.marks), 2) AS average_marks,
    ROUND(AVG(a.attendance_percentage), 2) AS average_attendance
FROM Students s
JOIN Marks m
    ON s.student_id = m.student_id
JOIN Attendance a
    ON s.student_id = a.student_id
    AND m.subject_id = a.subject_id
WHERE m.exam_type = 'Semester'
GROUP BY
    s.student_id,
    s.name,
    s.department
HAVING
    AVG(m.marks) < 50
    OR AVG(a.attendance_percentage) < 75
ORDER BY average_marks ASC;
"""

cursor.execute(query)

students = cursor.fetchall()

print("\n⚠️ STUDENTS REQUIRING ATTENTION")
print("=" * 75)

if not students:
    print("No students currently meet the risk criteria.")
else:
    print(
        f"{'ID':<8}"
        f"{'Name':<22}"
        f"{'Department':<15}"
        f"{'Avg Marks':<12}"
        f"{'Attendance'}"
    )

    print("-" * 75)

    for student in students:
        student_id, name, department, avg_marks, attendance = student

        print(
            f"{student_id:<8}"
            f"{name:<22}"
            f"{department:<15}"
            f"{avg_marks:<12}"
            f"{attendance}%"
        )

cursor.close()
connection.close()