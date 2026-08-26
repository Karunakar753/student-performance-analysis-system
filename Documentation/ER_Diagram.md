```mermaid
erDiagram
    STUDENTS ||--o{ MARKS : receives
    SUBJECTS ||--o{ MARKS : contains
    STUDENTS ||--o{ ATTENDANCE : has
    SUBJECTS ||--o{ ATTENDANCE : tracks
    SUBJECTS ||--o{ TEACHERS : taught_by

    STUDENTS {
        int student_id PK
        varchar name
        varchar gender
        varchar department
        int semester
        date dob
    }
    SUBJECTS {
        int subject_id PK
        varchar subject_name
        int credits
    }
    TEACHERS {
        int teacher_id PK
        varchar teacher_name
        int subject_id FK
    }
    MARKS {
        int mark_id PK
        int student_id FK
        int subject_id FK
        varchar exam_type
        int marks
    }
    ATTENDANCE {
        int attendance_id PK
        int student_id FK
        int subject_id FK
        decimal attendance_percentage
    }
```