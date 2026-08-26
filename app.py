import streamlit as st

from pages.dashboard import show_dashboard
from pages.top_performers import show_top_performers
from pages.subjects import show_subjects
from pages.departments import show_departments
from pages.students import show_students
from pages.at_risk import show_at_risk


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Student Performance System",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ============================================================
# PROFESSIONAL UI STYLING
# ============================================================

st.markdown("""
<style>

    /* ========================================================
       GLOBAL
    ======================================================== */

    .stApp {
        background-color: #F9F9F9;
    }

    .block-container {
        max-width: 1400px;
        padding-top: 1.5rem;
        padding-bottom: 4rem;
    }


    /* ========================================================
       HEADER
    ======================================================== */

    .app-header {
        background: linear-gradient(
            135deg,
            #0f172a 0%,
            #1e3a8a 55%,
            #2563eb 100%
        );

        border-radius: 18px;

        padding: 25px 30px;

        margin-bottom: 18px;

        box-shadow:
            0 10px 30px rgba(15, 23, 42, 0.18);
    }

    .app-header-title {
        color: #ffffff;
        font-size: 30px;
        font-weight: 750;
        margin: 0;
        line-height: 1.2;
    }

    .app-header-subtitle {
        color: #cbd5e1;
        font-size: 14px;
        margin-top: 7px;
    }


    /* ========================================================
       NAVIGATION
    ======================================================== */

    div.stButton > button {

        width: 100%;

        min-height: 46px;

        border-radius: 11px;

        border: 1px solid #dbe2ea;

        background-color: #ffffff;

        color: #1e293b;

        font-size: 14px;

        font-weight: 650;

        transition:
            all 0.2s ease;
    }

    div.stButton > button:hover {

        background-color: #eff6ff;

        border-color: #2563eb;

        color: #1d4ed8;

        transform: translateY(-2px);

        box-shadow:
            0 5px 14px rgba(37, 99, 235, 0.12);
    }


    /* ========================================================
       DIVIDER
    ======================================================== */

    hr {
        border: none;
        border-top: 1px solid #e2e8f0;
        margin: 22px 0;
    }


    /* ========================================================
       PAGE HEADINGS
    ======================================================== */

    h1 {
        color: #0f172a !important;
        font-weight: 750 !important;
    }

    h2 {
        color: #0f172a !important;
        font-weight: 700 !important;
    }

    h3 {
        color: #1e293b !important;
        font-weight: 650 !important;
    }


    /* ========================================================
       KPI CARDS
    ======================================================== */

    [data-testid="stMetric"] {

        background: #ffffff !important;

        border: 1px solid #e2e8f0;

        border-radius: 16px;

        padding: 20px 15px;

        min-height: 115px;

        box-shadow:
            0 4px 14px rgba(15, 23, 42, 0.06);
    }

    [data-testid="stMetricLabel"] {

        color: #64748b !important;

        font-size: 14px !important;

        font-weight: 600 !important;

        justify-content: center;
    }

    [data-testid="stMetricValue"] {

        color: #0f172a !important;

        font-size: 30px !important;

        font-weight: 750 !important;

        justify-content: center;
    }


    /* ========================================================
       TABLES
    ======================================================== */

    [data-testid="stDataFrame"] {

        border: 1px solid #e2e8f0;

        border-radius: 12px;

        overflow: hidden;

        box-shadow:
            0 3px 10px rgba(15, 23, 42, 0.05);
    }


    /* ========================================================
       INPUTS
    ======================================================== */

    div[data-baseweb="input"] {

        border-radius: 10px;
    }


    /* ========================================================
       SELECTBOX
    ======================================================== */

    div[data-baseweb="select"] {

        border-radius: 10px;
    }


    /* ========================================================
       SEARCH BUTTON
    ======================================================== */

    .stButton button[kind="primary"] {

        background-color: #1c148f;

        color: white;

        border: none;
    }


    /* ========================================================
       EXPANDERS
    ======================================================== */

    [data-testid="stExpander"] {

        border: 1px solid #e2e8f0;

        border-radius: 12px;

        background-color: #ffffff;
    }


    /* ========================================================
       ALERTS
    ======================================================== */

    [data-testid="stAlert"] {

        border-radius: 12px;
    }


    /* ========================================================
       FOOTER
    ======================================================== */

    .footer {

        text-align: center;

        color: #94a3b8;

        font-size: 12px;

        padding-top: 30px;

        padding-bottom: 10px;
    }

</style>
""", unsafe_allow_html=True)


# ============================================================
# SESSION STATE
# ============================================================

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"


# ============================================================
# PROFESSIONAL HEADER
# ============================================================

st.html("""
<div class="app-header">

    <div class="app-header-title">
        🎓 Student Performance System
    </div>

    <div class="app-header-subtitle">
        Academic Analytics Dashboard
        &nbsp;•&nbsp;
        MySQL
        &nbsp;•&nbsp;
        Python
        &nbsp;•&nbsp;
        Streamlit
    </div>

</div>
""")


# ============================================================
# NAVIGATION
# ============================================================

nav1, nav2, nav3, nav4, nav5, nav6 = st.columns(6)


with nav1:

    if st.button(
        "🏠 Dashboard",
        use_container_width=True
    ):
        st.session_state.page = "Dashboard"


with nav2:

    if st.button(
        "🏆 Top Performers",
        use_container_width=True
    ):
        st.session_state.page = "Top Performers"


with nav3:

    if st.button(
        "📚 Subjects",
        use_container_width=True
    ):
        st.session_state.page = "Subjects"


with nav4:

    if st.button(
        "🏫 Departments",
        use_container_width=True
    ):
        st.session_state.page = "Departments"


with nav5:

    if st.button(
        "🔎 Students",
        use_container_width=True
    ):
        st.session_state.page = "Students"


with nav6:

    if st.button(
        "⚠️ At-Risk",
        use_container_width=True
    ):
        st.session_state.page = "At-Risk"


# ============================================================
# DIVIDER
# ============================================================

st.divider()


# ============================================================
# PAGE ROUTING
# ============================================================

if st.session_state.page == "Dashboard":

    show_dashboard()


elif st.session_state.page == "Top Performers":

    show_top_performers()


elif st.session_state.page == "Subjects":

    show_subjects()


elif st.session_state.page == "Departments":

    show_departments()


elif st.session_state.page == "Students":

    show_students()


elif st.session_state.page == "At-Risk":

    show_at_risk()


# ============================================================
# FOOTER
# ============================================================

st.markdown("""
<div class="footer">
    Student Performance Analysis System
    &nbsp;•&nbsp;
    • Developed by Karunakar
</div>
""", unsafe_allow_html=True)