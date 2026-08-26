# Data Dictionary

## Students
- student_id: unique student identifier
- name: student full name
- gender: gender field
- department: academic department
- semester: current semester
- dob: date of birth

## Subjects
- subject_id: unique subject identifier
- subject_name: subject title
- credits: academic credit value

## Teachers
- teacher_id: unique teacher identifier
- teacher_name: teacher name
- subject_id: subject taught

## Marks
- mark_id: unique marks record
- student_id: student reference
- subject_id: subject reference
- exam_type: Internal 1, Internal 2, or Semester
- marks: score from 0 to 100

## Attendance
- attendance_id: unique attendance record
- student_id: student reference
- subject_id: subject reference
- attendance_percentage: 0 to 100
