"""Data-access functions used by the Streamlit pages."""

import pandas as pd

from backend.database import get_connection
from backend.queries import (
    DASHBOARD_KPI_QUERY,
    DEPARTMENT_PERFORMANCE_QUERY,
    SUBJECT_PERFORMANCE_QUERY,
    TOP_STUDENTS_QUERY,
)


def _read_query(query, params=None):
    """Run a query and always release its database connection."""
    connection = get_connection()
    try:
        return pd.read_sql(query, connection, params=params)
    finally:
        connection.close()


def get_top_students():
    return _read_query(TOP_STUDENTS_QUERY)


def get_dashboard_stats():
    stats = _read_query(DASHBOARD_KPI_QUERY)
    return stats.iloc[0].to_dict()


def get_subject_analysis():
    return _read_query(SUBJECT_PERFORMANCE_QUERY)


def get_department_analysis():
    return _read_query(DEPARTMENT_PERFORMANCE_QUERY)


def get_student_details(student_id):
    """Return semester marks and attendance for one student."""
    query = """
        SELECT s.student_id, s.name, s.department, s.semester,
               sub.subject_name, m.marks, a.attendance_percentage
        FROM Students AS s
        JOIN Marks AS m ON m.student_id = s.student_id
        JOIN Subjects AS sub ON sub.subject_id = m.subject_id
        LEFT JOIN Attendance AS a
            ON a.student_id = s.student_id AND a.subject_id = m.subject_id
        WHERE s.student_id = %s AND m.exam_type = 'Semester'
        ORDER BY sub.subject_id
    """
    return _read_query(query, params=(student_id,))
