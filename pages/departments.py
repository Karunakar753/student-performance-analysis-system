import streamlit as st

from backend.analytics import get_department_analysis


def show_departments():

    st.title("🏫 Department Performance")

    departments = get_department_analysis()

    st.subheader("Average Marks by Department")

    chart_data = departments.set_index(
        "department"
    )["average_marks"]

    st.bar_chart(chart_data)

    st.subheader("Detailed Department Analysis")

    st.dataframe(
        departments,
        use_container_width=True,
        hide_index=True
    )