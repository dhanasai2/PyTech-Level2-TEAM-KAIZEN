# 🏆 PyTech Arena 2026 – Level 2 Submission

<div align="center">

![Python](https://img.shields.io/badge/Python-3.13+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.0-092E20?style=for-the-badge&logo=django&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

**JNTUGV College | Intermediate Round**

*Two fully functional Python projects built for the PyTech Arena 2026 competition.*

---

[Problem 7: Pass/Fail Predictor](#-project-1-passfail-predictor-ml--classification) •
[Problem 9: Django Student Portal](#-project-2-django-student-portal)

---

</div>

## 📋 Table of Contents

- [Overview](#-overview)
- [Project 1: Pass/Fail Predictor](#-project-1-passfail-predictor-ml--classification)
  - [Problem Statement](#problem-statement)
  - [Dataset Source](#dataset-source)
  - [Features](#features)
  - [Project Structure](#project-structure)
  - [How to Run](#how-to-run)
  - [Sample Output](#sample-output)
  - [Tech Stack](#tech-stack)
- [Project 2: Django Student Portal](#-project-2-django-student-portal)
  - [Problem Statement](#problem-statement-1)
  - [Features](#features-1)
  - [Project Structure](#project-structure-1)
  - [How to Run](#how-to-run-1)
  - [Application Routes](#application-routes)
  - [Screenshots Walkthrough](#screenshots-walkthrough)
  - [Tech Stack](#tech-stack-1)
- [Evaluation Checklist](#-evaluation-checklist)
- [Author](#-author)

---

## 🔍 Overview

| # | Project | Problem | Type | Key Tech |
|---|---------|---------|------|----------|
| 1 | **Pass/Fail Predictor** | Problem 7 | ML – Classification | scikit-learn, OOP, File Handling |
| 2 | **Django Student Portal** | Problem 9 | Web App – CRUD | Django, ORM, Bootstrap 5 |

Both projects follow **clean, modular code structure** with proper **input validation**, **no hardcoded data**, and comprehensive **error handling**.

---

## 🤖 Project 1: Pass/Fail Predictor (ML – Classification)

### Problem Statement

> Build a machine learning model that predicts whether a student will **Pass** or **Fail** based on their exam scores and demographic features.

**Requirements from Problem 7:**
- ✅ Create target column → **Pass** if score > 40, else **Fail**
- ✅ Split dataset → **80% training**, **20% testing**
- ✅ Train **Logistic Regression** or **Decision Tree**
- ✅ Display **accuracy score**
- ✅ Predict result for **sample input**

**Mandatory structure requirements (Level 2 Instructions):**
- ✅ `main.py` → Menu and user interaction
- ✅ `model.py` → Class definitions and core logic (OOP)
- ✅ `data.txt` → Stores application data using file handling

---

### Dataset Source

📊 **Student Performance Dataset** from Kaggle  
🔗 https://www.kaggle.com/datasets/spscientist/students-performance-in-exams

| Property | Detail |
|----------|--------|
| **Total Records** | 1,000 students |
| **Features** | 8 columns |
| **Categorical** | gender, race/ethnicity, parental education, lunch, test prep |
| **Numeric** | math score, reading score, writing score |
| **Target** | Pass (all 3 scores > 40) / Fail |
| **Pass Rate** | 93.9% (939 Pass, 61 Fail) |

---

### Features

| Feature | Description |
|---------|-------------|
| 🧠 **Dual ML Models** | Choose between Logistic Regression and Decision Tree |
| 📊 **Accuracy Display** | Full classification report with precision, recall, F1-score |
| 🎯 **Live Prediction** | Enter any student's details and get instant Pass/Fail prediction |
| 📈 **Dataset Statistics** | View pass/fail counts, averages, and percentages |
| 💾 **Data Persistence** | All training info and predictions saved to `data.txt` |
| 📜 **Prediction History** | View and manage all past predictions |
| 🛡️ **Input Validation** | Handles all invalid inputs gracefully without crashing |
| 🏗️ **OOP Architecture** | Full `PassFailPredictor` class with clean methods |
| 🌐 **Web Dashboard** | Flask-based rich HTML/CSS dashboard with Chart.js (5 pages: Dashboard, Train, Predict, Statistics, History) |

---

### Project Structure

```
PassFail_Predictor/
│
├── 📄 main.py                    # Menu-driven terminal interface
│     ├── print_menu()            # Display interactive menu
│     ├── load_and_train()        # Load dataset & train model
│     ├── predict_sample()        # Get user input & predict
│     ├── view_accuracy()         # Show model performance
│     ├── view_statistics()       # Dataset statistics
│     └── view_history()          # Prediction history
│
├── 📄 model.py                   # PassFailPredictor class (OOP + ML)
│     ├── load_data()             # CSV loading
│     ├── preprocess()            # Label encoding + feature extraction
│     ├── train()                 # Model training (80/20 split)
│     ├── predict_sample()        # Single prediction
│     └── _save_*/_load_*()       # File handling (data.txt)
│
├── 📄 app.py                     # Flask web dashboard server
│     ├── dashboard()             # Main dashboard route
│     ├── api_train()             # POST /api/train
│     ├── api_predict()           # POST /api/predict
│     ├── api_history()           # GET /api/history
│     └── api_clear_history()     # POST /api/clear-history
│
├── 📁 templates/
│   └── dashboard.html            # Rich HTML/CSS/JS web dashboard (dark theme, Chart.js)
│
├── 📄 data.txt                   # JSON – training info & prediction history
├── 📄 StudentsPerformance.csv    # Kaggle dataset (1000 records)
├── 📄 requirements.txt           # Python dependencies
├── 📄 files.txt                  # Project file listing
└── 📄 README.md                  # Project documentation
```

---

### How to Run

#### Prerequisites
- Python 3.10 or higher

#### Step 1 – Navigate to the project
```bash
cd "PassFail Predictor"
```

#### Step 2 – Install dependencies
```bash
pip install -r requirements.txt
```

#### Step 3 – Run the terminal application
```bash
python main.py
```

#### Step 3b – Or run the Web Dashboard (Flask)
```bash
python app.py
```
Then open **http://127.0.0.1:5000** in your browser.

#### Step 4 – Interactive Menu
```
=======================================================
       STUDENT PASS/FAIL PREDICTOR
       (ML Classification Project)
=======================================================

┌─────────────────────────────────────┐
│          MAIN MENU                  │
├─────────────────────────────────────┤
│  1. Load & Train Model              │
│  2. View Model Accuracy             │
│  3. View Dataset Statistics          │
│  4. Predict for Sample Input        │
│  5. View Prediction History         │
│  6. Clear Prediction History        │
│  7. Exit                            │
└─────────────────────────────────────┘

  Enter your choice (1-7): _
```

---

#### Training Results
```
  ✓ Loaded 1000 student records from dataset.

  Choose algorithm:
    1. Logistic Regression
    2. Decision Tree

  Training Logistic Regression...
  ✓ Model trained successfully!
  ✓ Accuracy: 98.50%

  Classification Report:
                precision    recall  f1-score   support
        Fail       0.93      0.88      0.90        16
        Pass       0.99      0.99      0.99       184
    accuracy                           0.98       200
```

#### Prediction Result
```
  ┌───────────────────────────────────┐
  │  PREDICTION RESULT: Pass          │
  ├───────────────────────────────────┤
  │  Math Score    : 70               │
  │  Reading Score : 65               │
  │  Writing Score : 60               │
  └───────────────────────────────────┘
```

#### Model Performance Comparison

| Algorithm | Accuracy | Precision (Fail) | Recall (Fail) |
|-----------|----------|-------------------|---------------|
| **Logistic Regression** | 98.50% | 0.93 | 0.88 |
| **Decision Tree** | 100.00% | 1.00 | 1.00 |

---

### Tech Stack

| Technology | Purpose |
|-----------|---------|
| **Python 3.13** | Core language |
| **scikit-learn** | ML models (LogisticRegression, DecisionTreeClassifier) |
| **Flask** | Web dashboard server |
| **Chart.js** | Interactive dashboard charts (CDN) |
| **NumPy** | Numerical computations |
| **CSV module** | Dataset loading |
| **JSON module** | Data persistence to `data.txt` |
| **LabelEncoder** | Categorical feature encoding |

---

## 🌐 Project 2: Django Student Portal

### Problem Statement

> Build a Django web application for managing student records with user authentication and full CRUD operations.

**Requirements from Problem 9:**
- ✅ User **registration** and **login**
- ✅ **Add** / **Update** / **Delete** student records
- ✅ Use **Django ORM**
- ✅ Display data using **templates**

---

### Features

| Feature | Description |
|---------|-------------|
| 🔐 **User Registration** | New users can sign up with username, email, and password |
| 🔑 **User Login/Logout** | Secure authentication with session management |
| 📊 **Dashboard** | Overview page with student stats, charts, and quick actions |
| ➕ **Add Student** | Full form with 10 fields and validation |
| ✏️ **Edit Student** | Update any student record |
| 🗑️ **Delete Student** | Delete with confirmation dialog |
| 📋 **Student List** | View all students in a searchable table |
| 🔍 **Search** | Filter by name, roll number, or department |
| 👁️ **Student Detail** | View complete student information |
| ⚙️ **Admin Panel** | Full Django admin configured with filters and search |
| 🎨 **Premium UI** | Dark-themed design with glassmorphism, animations, Chart.js charts |
| 🛡️ **Protected Routes** | All CRUD pages require authentication |
| ✅ **Form Validation** | Server-side validation with error messages |

---

### Project Structure

```
StudentPortal/
│
├── 📄 manage.py                          # Django CLI
├── 📄 requirements.txt                   # Dependencies
├── 📄 README.md                          # Documentation
├── 📄 files.txt                          # Project file listing
├── 📄 db.sqlite3                         # SQLite database
│
├── 📁 studentportal/                     # Django project config
│   ├── __init__.py                       # Package initializer
│   ├── settings.py                       # App config, auth settings
│   ├── urls.py                           # Root URL routing
│   ├── wsgi.py                           # WSGI entry point
│   └── asgi.py                           # ASGI entry point
│
├── 📁 students/                          # Main application
│   ├── __init__.py                       # Package initializer
│   ├── models.py                         # Student model (ORM)
│   │     └── Student                     # 12 fields, Meta ordering
│   ├── views.py                          # 7 views (auth + CRUD + dashboard)
│   │     ├── register_view()             # User registration
│   │     ├── dashboard_view()            # Dashboard with stats & charts
│   │     ├── student_list()              # List + search
│   │     ├── student_detail()            # View single record
│   │     ├── student_create()            # Add new student
│   │     ├── student_update()            # Edit student
│   │     └── student_delete()            # Delete with confirm
│   ├── forms.py                          # StudentForm + RegistrationForm
│   ├── urls.py                           # 9 URL patterns
│   ├── admin.py                          # Admin configuration
│   ├── apps.py                           # App configuration
│   ├── tests.py                          # Test file
│   └── migrations/                       # Database migrations
│
└── 📁 templates/students/                # HTML Templates (premium dark theme)
    ├── base.html                         # Base layout – navbar, sidebar
    ├── login.html                        # Login – glassmorphism design
    ├── register.html                     # Registration – animated form
    ├── dashboard.html                    # Dashboard – stats cards, Chart.js charts
    ├── student_list.html                 # Student table – search, badges
    ├── student_detail.html               # Detail view – card layout
    ├── student_form.html                 # Add/Edit form – validated inputs
    └── student_confirm_delete.html       # Delete confirmation – warning card
```

---

### How to Run

#### Prerequisites
- Python 3.10 or higher

#### Step 1 – Navigate to the project
```bash
cd StudentPortal
```

#### Step 2 – Install dependencies
```bash
pip install -r requirements.txt
```

#### Step 3 – Apply database migrations
```bash
python manage.py migrate
```

#### Step 4 – Create a superuser (optional, for admin panel)
```bash
python manage.py createsuperuser
```

#### Step 5 – Start the server
```bash
python manage.py runserver
```

#### Step 6 – Open in browser
| Page | URL |
|------|-----|
| 🏠 **Home / Student List** | http://127.0.0.1:8000/ |
| � **Dashboard** | http://127.0.0.1:8000/dashboard/ |
| �🔑 **Login** | http://127.0.0.1:8000/login/ |
| 📝 **Register** | http://127.0.0.1:8000/register/ |
| ⚙️ **Admin Panel** | http://127.0.0.1:8000/admin/ |

> **Default Admin:** `admin` / `admin123`

---

### Application Routes

| Method | URL | View | Auth Required | Description |
|--------|-----|------|:---:|-------------|
| GET/POST | `/register/` | `register_view` | ❌ | User registration |
| GET/POST | `/login/` | `LoginView` | ❌ | User login |
| POST | `/logout/` | `LogoutView` | ✅ | User logout |
| GET | `/` | `student_list` | ✅ | List all students + search |
| GET | `/student/<id>/` | `student_detail` | ✅ | View student details |
| GET/POST | `/student/add/` | `student_create` | ✅ | Add new student |
| GET/POST | `/student/<id>/edit/` | `student_update` | ✅ | Update student |
| GET/POST | `/student/<id>/delete/` | `student_delete` | ✅ | Delete student |

---

### Screenshots Walkthrough

#### 🔑 Login Page
> Clean login form with validation – directs to Register for new users.

#### 📝 Registration Page
> Sign up with username, email, and password – auto-login after registration.

#### 📋 Student List
> Table view of all students with search bar, badges, and action buttons (View / Edit / Delete).

#### ➕ Add/Edit Student Form
> 10-field form with date picker, dropdowns, validation errors displayed inline.

#### 👁️ Student Detail
> Two-column layout showing all student information with timestamps.

#### 🗑️ Delete Confirmation
> Red-themed warning card with cancel/confirm buttons.

---

### Tech Stack

| Technology | Purpose |
|-----------|---------|
| **Django 6.0** | Web framework, ORM, authentication |
| **SQLite** | Database (built-in) |
| **Bootstrap 5.3** | Responsive UI framework (CDN) |
| **Bootstrap Icons** | Icon library (CDN) |
| **Chart.js 4.4.0** | Interactive dashboard charts (CDN) |
| **Animate.css 4.1.1** | CSS animations (CDN) |
| **Google Fonts (Inter)** | Typography (CDN) |
| **Django Templates** | Server-side rendering |

---

## ✅ Evaluation Checklist

### Level 2 Mandatory Requirements

| Criteria | Pass/Fail Predictor | Student Portal |
|----------|:---:|:---:|
| **Requirement Coverage** (10 marks) | ✅ All 5 requirements met | ✅ All 4 requirements met |
| **Code Structure** (10 marks) | ✅ `main.py` + `model.py` + `data.txt` | ✅ Django project structure |
| **Logic Implementation** (15 marks) | ✅ ML pipeline, encoding, train/test | ✅ Full CRUD + Auth |
| **Output Correctness** (10 marks) | ✅ 98.5%–100% accuracy | ✅ All operations verified |
| **Input Validation** (5 marks) | ✅ Score ranges, menu choices | ✅ Form validation, auth guards |

### Level 2 Instruction Compliance

| Rule | Status |
|------|:---:|
| No hardcoded data | ✅ |
| Proper input validation | ✅ |
| Clean modular structure | ✅ |
| OOP with class in `model.py` | ✅ |
| File handling with `data.txt` | ✅ |
| Program runs without crashes | ✅ |
| Only built-in + allowed libraries | ✅ |
| README with problem, dataset, run instructions | ✅ |
| `requirements.txt` included | ✅ |
| Dataset source credited | ✅ |

---

## 👤 Author

**PyTech Arena 2026 – Level 2 Submission**  
JNTUGV College

---

<div align="center">

*Built with ❤️ for PyTech Arena 2026*

</div>
