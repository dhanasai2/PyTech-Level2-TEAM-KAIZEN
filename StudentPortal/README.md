# Django Student Portal

## Problem Chosen
**Problem 9: Django Student Portal** – PyTech Arena 2026, Level 2

## Dataset Source
No external dataset required. Student records are managed via the application using Django ORM with SQLite database.

## How It Works
- **User Registration & Login** – Users can register a new account and login
- **Dashboard** – Overview page with student stats, charts, and quick actions
- **Add Student** – Create new student records with full details
- **Update Student** – Edit existing student information
- **Delete Student** – Remove student records with confirmation
- **View Students** – List all students with search functionality
- **Django ORM** – All database operations use Django's built-in ORM
- **Django Admin Panel** – Full admin interface configured
- **Premium UI** – Dark-themed responsive design with Chart.js, Animate.css, glassmorphism effects

## Project Structure
```
StudentPortal/
├── manage.py                  # Django management script
├── requirements.txt           # Python dependencies
├── README.md                  # This file
├── files.txt                  # Project file listing
├── db.sqlite3                 # SQLite database
├── studentportal/             # Django project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── students/                  # Students app
│   ├── __init__.py
│   ├── models.py              # Student model (Django ORM)
│   ├── views.py               # CRUD views + authentication + dashboard
│   ├── forms.py               # Student & Registration forms
│   ├── urls.py                # URL routing
│   ├── admin.py               # Admin panel configuration
│   ├── apps.py                # App configuration
│   ├── tests.py               # Test file
│   └── migrations/            # Database migrations
│       └── 0001_initial.py
└── templates/
    └── students/              # HTML templates (premium dark theme)
        ├── base.html               # Base layout – navbar, sidebar
        ├── login.html              # User login – glassmorphism design
        ├── register.html           # User registration – animated form
        ├── dashboard.html          # Dashboard – stats cards, charts
        ├── student_list.html       # Student table – search, badges
        ├── student_detail.html     # View student details – card layout
        ├── student_form.html       # Add/Edit form – validated inputs
        └── student_confirm_delete.html  # Delete confirmation
```

## How to Run

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Apply Database Migrations
```bash
python manage.py migrate
```

### 3. Create a Superuser (for admin access)
```bash
python manage.py createsuperuser
```

### 4. Run the Development Server
```bash
python manage.py runserver
```

### 5. Access the Application
- **Student Portal:** http://127.0.0.1:8000/
- **Admin Panel:** http://127.0.0.1:8000/admin/

### Default Admin Credentials
- Username: `admin`
- Password: `admin123`

## Features
| Feature | URL |
|---------|-----|
| Login | `/login/` |
| Register | `/register/` |
| Dashboard | `/dashboard/` |
| Student List | `/` |
| Add Student | `/student/add/` |
| View Student | `/student/<id>/` |
| Edit Student | `/student/<id>/edit/` |
| Delete Student | `/student/<id>/delete/` |
| Admin Panel | `/admin/` |

## UI Features
- Dark-themed premium design with gradient accents
- Glassmorphism login & register forms
- Animated transitions (Animate.css)
- Interactive dashboard charts (Chart.js)
- Responsive sidebar navigation
- Bootstrap 5 components with custom styling
- Bootstrap Icons throughout

## Technologies Used
- Python 3.x
- Django 4.2+ (Web framework, ORM, authentication)
- SQLite (default database)
- Bootstrap 5.3 (CDN – responsive UI)
- Bootstrap Icons (CDN – icon library)
- Chart.js 4.4.0 (CDN – dashboard charts)
- Animate.css 4.1.1 (CDN – animations)
- Google Fonts (Inter – typography)
