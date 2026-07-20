# Student Information Management System

A complete Django-based Student Information Management System for a college project. The application provides dashboard-based student, course, subject, faculty, enrollment, examination, and result management with PostgreSQL integration.

## Features

- Dashboard with summary cards for:
  - Total Students
  - Total Courses
  - Total Subjects
  - Total Faculty
  - Total Enrollments
  - Total Exams
  - Total Results
- Recent records sections for students, exams, and results
- Full CRUD support for:
  - Students
  - Courses
  - Subjects
  - Faculty
  - Enrollments
  - Examinations
  - Results
- Search and pagination on list pages
- Delete confirmation dialogs
- Success and error messages
- Bootstrap 5 responsive UI
- PostgreSQL database support
- Form validation and model-level constraints

## Project Structure

```text
Student Management System/
├── config/
├── courses/
├── enrollments/
├── examinations/
├── faculty/
├── results/
├── static/
├── students/
├── subjects/
├── templates/
├── manage.py
├── db.sqlite3
└── README.md
```

## Main Modules

### Student Management
- Student ID
- First name and last name
- Gender
- Date of birth
- Phone
- Email
- Address
- Course
- Current semester

### Course Management
- Course code
- Course name
- Duration
- Description

### Subject Management
- Subject code
- Subject name
- Course
- Faculty
- Semester
- Credit hours
- Description

### Faculty Management
- Faculty ID
- Name
- Email
- Phone
- Qualification
- Department
- Address
- Joining date

### Enrollment Management
- Student
- Subject
- Academic year
- Semester
- Enrollment date
- Prevent duplicate enrollment

### Examination Management
- Subject
- Exam name
- Exam type
- Exam date
- Total marks
- Pass marks
- Semester
- Academic year
- Validation for pass marks <= total marks

### Result Management
- Student
- Exam
- Subject
- Obtained marks
- Grade
- Grade point
- Percentage
- Remarks
- Auto-calculated pass/fail status

## Technology Stack

- Python
- Django
- PostgreSQL
- HTML
- CSS
- Bootstrap 5
- JavaScript
- Django Templates

## Installation

1. Clone or open the project folder.
2. Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install django psycopg2-binary Pillow
```

4. Create the PostgreSQL database:

```sql
CREATE DATABASE student_management_system;
```

5. Update database settings in `config/settings.py` if needed.

6. Apply migrations:

```bash
python manage.py migrate
```

7. Run the development server:

```bash
python manage.py runserver
```

8. Open the browser at:

```text
http://127.0.0.1:8000/
```

## Database Configuration

The project is configured to use PostgreSQL with the following default settings:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'student_management_system',
        'USER': 'postgres',
        'PASSWORD': 'melina@55',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## Notes

- Login, registration, authentication, and admin features are intentionally not implemented.
- The application starts directly from the dashboard.
- The project follows Django Class-Based Views and template inheritance.

## Running the Project

From the project root:

```bash
python manage.py runserver
```

## Author

College project implementation using Django and PostgreSQL.
