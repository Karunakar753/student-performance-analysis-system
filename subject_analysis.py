import mysql.connector

# Connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="system123",
    database="student_performance"
)

cursor = connection.cursor()

# Subject performance analysis
query = """
SELECT
    sub.subject_name,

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
        100 * SUM(CASE
            WHEN m.marks >= 40 THEN 1
            ELSE 0
        END) / COUNT(*),
        2
    ) AS pass_percentage

FROM Subjects sub

JOIN Marks m
    ON sub.subject_id = m.subject_id

WHERE m.exam_type = 'Semester'

GROUP BY
    sub.subject_id,
    sub.subject_name

ORDER BY average_marks DESC;
"""

cursor.execute(query)

subjects = cursor.fetchall()

# Display results
print("\n📚 SUBJECT PERFORMANCE ANALYSIS")
print("=" * 100)

print(
    f"{'Subject':<30}"
    f"{'Average':<12}"
    f"{'Highest':<10}"
    f"{'Lowest':<10}"
    f"{'Pass':<8}"
    f"{'Fail':<8}"
    f"{'Pass %'}"
)

print("-" * 100)

for subject in subjects:

    (
        subject_name,
        average_marks,
        highest_marks,
        lowest_marks,
        pass_count,
        fail_count,
        pass_percentage
    ) = subject

    print(
        f"{subject_name:<30}"
        f"{average_marks:<12}"
        f"{highest_marks:<10}"
        f"{lowest_marks:<10}"
        f"{pass_count:<8}"
        f"{fail_count:<8}"
        f"{pass_percentage}%"
    )

# Find best and worst subjects
if subjects:

    best_subject = subjects[0]
    worst_subject = subjects[-1]

    print("\n" + "=" * 100)

    print(
        f"🏆 Best Performing Subject : "
        f"{best_subject[0]} "
        f"({best_subject[1]} average)"
    )

    print(
        f"📉 Lowest Performing Subject : "
        f"{worst_subject[0]} "
        f"({worst_subject[1]} average)"
    )

print("=" * 100)

# Close connection
cursor.close()
connection.close()