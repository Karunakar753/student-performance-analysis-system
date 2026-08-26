# Test Plan

| Test | Validation |
|---|---|
| Student count | Students table count equals dataset |
| Subject count | Subjects table count equals dataset |
| Marks range | Every mark is 0-100 |
| Attendance range | Every attendance value is 0-100 |
| Foreign keys | No orphan student/subject references |
| Student average | SQL average matches independently calculated average |
| Pass percentage | SQL result matches validated calculation |
| Top 10 | Ranking agrees with sorted averages |
| Low attendance | All returned attendance values are below 75 |
| Dashboard | Excel values match source calculations |
