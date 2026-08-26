import mysql.connector

# Connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Something",
    database="student_performance"
)

cursor = connection.cursor()

# Find top 10 students
query = """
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
LIMIT 10
"""

cursor.execute(query)

top_students = cursor.fetchall()

print("\n🏆 TOP 10 STUDENTS")
print("-" * 60)
print(f"{'Rank':<6}{'Name':<22}{'Department':<15}{'Average'}")
print("-" * 60)

for rank, student in enumerate(top_students, start=1):
    student_id, name, department, average = student

    print(
        f"{rank:<6}"
        f"{name:<22}"
        f"{department:<15}"
        f"{average}"
    )

cursor.close()
connection.close()