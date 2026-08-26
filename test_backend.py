from backend.analytics import (
    get_top_students,
    get_dashboard_stats,
    get_subject_analysis,
    get_department_analysis
)


print("\n🏆 TOP STUDENTS")
print(get_top_students())


print("\n📊 DASHBOARD")
print(get_dashboard_stats())


print("\n📚 SUBJECTS")
print(get_subject_analysis())


print("\n🏫 DEPARTMENTS")
print(get_department_analysis())