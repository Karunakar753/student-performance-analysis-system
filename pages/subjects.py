import streamlit as st

from backend.analytics import get_subject_analysis


def show_subjects():

    st.title("📚 Subject Performance")

    subjects = get_subject_analysis()

    st.subheader("Average Marks by Subject")

    chart_data = subjects.set_index(
        "subject_name"
    )["average_marks"]

    st.bar_chart(chart_data)

    st.subheader("Detailed Subject Analysis")

    st.dataframe(
        subjects,
        use_container_width=True,
        hide_index=True
    )