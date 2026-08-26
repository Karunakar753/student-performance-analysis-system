import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="system123",
    database="student_performance"
)

cursor = connection.cursor()

student_id = int(input("Enter Student ID: "))

query = """
SELECT
    s.student_id,
    s.name,
    s.department,
    s.semester,
    sub.subject_name,
    m.marks,
    a.attendance_percentage
FROM Students s
JOIN Marks m
    ON s.student_id = m.student_id
JOIN Subjects sub
    ON m.subject_id = sub.subject_id
JOIN Attendance a
    ON s.student_id = a.student_id
    AND m.subject_id = a.subject_id
WHERE s.student_id = %s
  AND m.exam_type = 'Semester'
ORDER BY sub.subject_id
"""

cursor.execute(query, (student_id,))
records = cursor.fetchall()

if not records:
    print("\n❌ Student not found.")
else:
    first = records[0]

    print("\n" + "=" * 65)
    print("👨‍🎓 STUDENT PERFORMANCE REPORT")
    print("=" * 65)

    print(f"Student ID : {first[0]}")
    print(f"Name       : {first[1]}")
    print(f"Department : {first[2]}")
    print(f"Semester   : {first[3]}")

    print("\n📚 SUBJECT PERFORMANCE")
    print("-" * 65)
    print(f"{'Subject':<30}{'Marks':<10}{'Attendance'}")
    print("-" * 65)

    total_marks = 0
    total_attendance = 0

    for record in records:
        subject = record[4]
        marks = record[5]
        attendance = record[6]

        total_marks += marks
        total_attendance += attendance

        print(f"{subject:<30}{marks:<10}{attendance}%")

    average_marks = total_marks / len(records)
    average_attendance = total_attendance / len(records)

    if average_marks >= 90:
        grade = "A+"
    elif average_marks >= 80:
        grade = "A"
    elif average_marks >= 70:
        grade = "B"
    elif average_marks >= 60:
        grade = "C"
    elif average_marks >= 50:
        grade = "D"
    elif average_marks >= 40:
        grade = "E"
    else:
        grade = "F"

    strongest = max(records, key=lambda x: x[5])
    weakest = min(records, key=lambda x: x[5])

    print("\n📊 OVERALL PERFORMANCE")
    print("-" * 65)
    print(f"Average Marks      : {average_marks:.2f}")
    print(f"Average Attendance : {average_attendance:.2f}%")
    print(f"Grade              : {grade}")
    print(f"Strongest Subject  : {strongest[4]} ({strongest[5]})")
    print(f"Weakest Subject    : {weakest[4]} ({weakest[5]})")

cursor.close()
connection.close()