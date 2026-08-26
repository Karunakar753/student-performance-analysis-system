import streamlit as st

from backend.analytics import get_dashboard_stats


def show_dashboard():

    st.title("📊 Dashboard")

    st.write(
        "Overview of student academic performance."
    )

    stats = get_dashboard_stats()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "👨‍🎓 Total Students",
            int(stats["total_students"])
        )

    with col2:
        st.metric(
            "📊 Average Marks",
            f"{stats['average_marks']:.2f}"
        )

    with col3:
        st.metric(
            "🏆 Highest Marks",
            int(stats["highest_marks"])
        )

    with col4:
        st.metric(
            "✅ Pass Percentage",
            f"{stats['pass_percentage']:.2f}%"
        )