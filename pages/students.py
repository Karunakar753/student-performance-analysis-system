import streamlit as st

from backend.analytics import get_student_details


def show_students():

    st.title("🔎 Student Search")

    st.write(
        "Search for an individual student's academic performance."
    )

    student_id = st.number_input(
        "Enter Student ID",
        min_value=1001,
        step=1
    )

    if st.button(
        "🔍 Search Student",
        use_container_width=True
    ):

        student_data = get_student_details(student_id)

        if student_data.empty:

            st.error("❌ Student not found.")

            return

        first = student_data.iloc[0]

        st.success(
            f"Student found: {first['name']}"
        )

        st.subheader("👨‍🎓 Student Information")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.write(
                f"**Name:** {first['name']}"
            )

        with col2:
            st.write(
                f"**Department:** {first['department']}"
            )

        with col3:
            st.write(
                f"**Semester:** {first['semester']}"
            )

        average_marks = student_data["marks"].mean()

        average_attendance = (
            student_data[
                "attendance_percentage"
            ].mean()
        )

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

        st.divider()

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "📊 Average Marks",
                f"{average_marks:.2f}"
            )

        with col2:
            st.metric(
                "📅 Attendance",
                f"{average_attendance:.2f}%"
            )

        with col3:
            st.metric(
                "🎓 Grade",
                grade
            )

        st.subheader("📚 Subject Performance")

        display_data = student_data[
            [
                "subject_name",
                "marks",
                "attendance_percentage"
            ]
        ].copy()

        display_data.columns = [
            "Subject",
            "Marks",
            "Attendance %"
        ]

        st.dataframe(
            display_data,
            use_container_width=True,
            hide_index=True
        )