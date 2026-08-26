import mysql.connector


# Connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="system123",
    database="student_performance"
)

cursor = connection.cursor()


# -----------------------------
# 1. Total Students
# -----------------------------

cursor.execute("""
    SELECT COUNT(*)
    FROM Students
""")

total_students = cursor.fetchone()[0]


# -----------------------------
# 2. Average Marks
# -----------------------------

cursor.execute("""
    SELECT ROUND(AVG(marks), 2)
    FROM Marks
""")

average_marks = cursor.fetchone()[0]


# -----------------------------
# 3. Highest Marks
# -----------------------------

cursor.execute("""
    SELECT MAX(marks)
    FROM Marks
""")

highest_marks = cursor.fetchone()[0]


# -----------------------------
# 4. Lowest Marks
# -----------------------------

cursor.execute("""
    SELECT MIN(marks)
    FROM Marks
""")

lowest_marks = cursor.fetchone()[0]


# -----------------------------
# 5. Pass Percentage
# -----------------------------

cursor.execute("""
    SELECT ROUND(
        100 * SUM(CASE WHEN marks >= 40 THEN 1 ELSE 0 END)
        / COUNT(*),
        2
    )
    FROM Marks
""")

pass_percentage = cursor.fetchone()[0]


# -----------------------------
# 6. Average Attendance
# -----------------------------

cursor.execute("""
    SELECT ROUND(AVG(attendance_percentage), 2)
    FROM Attendance
""")

average_attendance = cursor.fetchone()[0]


# -----------------------------
# Display Results
# -----------------------------

print("\n📊 STUDENT PERFORMANCE STATISTICS")
print("=" * 50)

print(f"👨‍🎓 Total Students     : {total_students}")
print(f"📊 Average Marks      : {average_marks}")
print(f"🏆 Highest Marks      : {highest_marks}")
print(f"📉 Lowest Marks       : {lowest_marks}")
print(f"✅ Pass Percentage    : {pass_percentage}%")
print(f"📅 Average Attendance : {average_attendance}%")

print("=" * 50)


# Close connection
cursor.close()
connection.close()