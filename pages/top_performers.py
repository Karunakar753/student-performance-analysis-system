import streamlit as st

from backend.analytics import get_top_students


def show_top_performers():

    st.title("🏆 Top Performers")

    st.write(
        "Top 10 students based on semester average marks."
    )

    students = get_top_students()

    display_students = students.copy()

    display_students.insert(
        0,
        "Rank",
        range(1, len(display_students) + 1)
    )

    st.dataframe(
        display_students,
        use_container_width=True,
        hide_index=True
    )