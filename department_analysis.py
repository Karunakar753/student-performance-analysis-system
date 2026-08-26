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
    s.department,

    COUNT(DISTINCT s.student_id) AS total_students,

    ROUND(AVG(m.marks), 2) AS average_marks,

    MAX(m.marks) AS highest_marks,

    MIN(m.marks) AS lowest_marks,

    SUM(CASE
        WHEN m.marks >= 40 THEN 1
        ELSE 0
    END) AS pass_count,

    SUM(CASE
        WHEN m.marks < 40 THEN 1
        ELSE 0
    END) AS fail_count,

    ROUND(
        100 * SUM(
            CASE
                WHEN m.marks >= 40 THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) AS pass_percentage

FROM Students s

JOIN Marks m
    ON s.student_id = m.student_id

WHERE m.exam_type = 'Semester'

GROUP BY s.department

ORDER BY average_marks DESC;
"""

cursor.execute(query)

departments = cursor.fetchall()

print("\n🏫 DEPARTMENT PERFORMANCE ANALYSIS")
print("=" * 100)

print(
    f"{'Department':<15}"
    f"{'Students':<12}"
    f"{'Average':<12}"
    f"{'Highest':<10}"
    f"{'Lowest':<10}"
    f"{'Pass':<8}"
    f"{'Fail':<8}"
    f"{'Pass %'}"
)

print("-" * 100)

for department in departments:

    (
        name,
        total_students,
        average_marks,
        highest_marks,
        lowest_marks,
        pass_count,
        fail_count,
        pass_percentage
    ) = department

    print(
        f"{name:<15}"
        f"{total_students:<12}"
        f"{average_marks:<12}"
        f"{highest_marks:<10}"
        f"{lowest_marks:<10}"
        f"{pass_count:<8}"
        f"{fail_count:<8}"
        f"{pass_percentage}%"
    )

if departments:

    best_department = departments[0]
    worst_department = departments[-1]

    print("\n" + "=" * 100)

    print(
        f"🏆 Best Performing Department : "
        f"{best_department[0]} "
        f"({best_department[2]} average)"
    )

    print(
        f"📉 Lowest Performing Department : "
        f"{worst_department[0]} "
        f"({worst_department[2]} average)"
    )

print("=" * 100)

cursor.close()
connection.close()