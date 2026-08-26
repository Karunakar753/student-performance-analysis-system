import pandas as pd
import streamlit as st

from backend.database import get_connection


def _read_query(query):
    connection = get_connection()
    try:
        return pd.read_sql(query, connection)
    finally:
        connection.close()


def get_at_risk_students():
    """Return students with either low marks or low attendance."""
    return _read_query("""
        WITH mark_averages AS (
            SELECT student_id, AVG(marks) AS average_marks
            FROM Marks
            GROUP BY student_id
        ), attendance_averages AS (
            SELECT student_id, AVG(attendance_percentage) AS average_attendance
            FROM Attendance
            GROUP BY student_id
        )
        SELECT s.student_id, s.name, s.department,
               ROUND(m.average_marks, 2) AS average_marks,
               ROUND(a.average_attendance, 2) AS average_attendance
        FROM Students AS s
        JOIN mark_averages AS m ON m.student_id = s.student_id
        JOIN attendance_averages AS a ON a.student_id = s.student_id
        WHERE m.average_marks < 40 OR a.average_attendance < 75
        ORDER BY average_marks ASC
    """)


def get_at_risk_by_reason():
    """Return at-risk students along with the reason they need support."""
    return _read_query("""
        WITH mark_averages AS (
            SELECT student_id, AVG(marks) AS average_marks
            FROM Marks
            GROUP BY student_id
        ), attendance_averages AS (
            SELECT student_id, AVG(attendance_percentage) AS average_attendance
            FROM Attendance
            GROUP BY student_id
        )
        SELECT s.student_id, s.name, s.department,
               ROUND(m.average_marks, 2) AS average_marks,
               ROUND(a.average_attendance, 2) AS average_attendance,
               CASE
                   WHEN m.average_marks < 40 AND a.average_attendance < 75
                       THEN 'Low Marks & Low Attendance'
                   WHEN m.average_marks < 40 THEN 'Low Marks'
                   ELSE 'Low Attendance'
               END AS risk_reason
        FROM Students AS s
        JOIN mark_averages AS m ON m.student_id = s.student_id
        JOIN attendance_averages AS a ON a.student_id = s.student_id
        WHERE m.average_marks < 40 OR a.average_attendance < 75
        ORDER BY average_marks ASC
    """)


def show_at_risk():
    """Render the at-risk student page expected by ``app.py``."""
    st.title("At-Risk Students")
    st.write("Students with low marks or attendance who may need support.")

    students = get_at_risk_by_reason()
    if students.empty:
        st.success("No students currently meet the at-risk criteria.")
        return

    st.metric("Students requiring attention", len(students))
    st.dataframe(students, use_container_width=True, hide_index=True)
