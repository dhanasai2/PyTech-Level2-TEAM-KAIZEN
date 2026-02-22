# Pass/Fail Predictor (ML – Classification)

## Problem Chosen
**Problem 7: Pass/Fail Predictor** – PyTech Arena 2026, Level 2

## Dataset Source
**Student Performance Dataset** from Kaggle:  
https://www.kaggle.com/datasets/spscientist/students-performance-in-exams

The dataset contains **1000 student records** with the following features:
- Gender
- Race/Ethnicity
- Parental Level of Education
- Lunch Type
- Test Preparation Course
- Math Score, Reading Score, Writing Score

## How It Works
- A **target column** is created: **Pass** if all three scores > 40, else **Fail**
- Categorical features are label-encoded
- Dataset is split **80% training / 20% testing**
- Supports **Logistic Regression** and **Decision Tree** classifiers
- Displays **accuracy score** and **classification report**
- Stores training results and prediction history in `data.txt`
- **Web Dashboard**: Flask-based rich HTML/CSS dashboard with Chart.js charts

## Project Structure
```
PassFail_Predictor/
├── main.py                    # Menu-driven terminal interface
├── model.py                   # PassFailPredictor class (OOP + ML logic)
├── data.txt                   # Stores training info & predictions (file handling)
├── StudentsPerformance.csv    # Dataset (1000 records)
├── app.py                     # Flask web dashboard server
├── templates/
│   └── dashboard.html         # Rich HTML/CSS/JS web dashboard (dark theme)
├── requirements.txt           # Python dependencies
├── files.txt                  # Project file listing
└── README.md                  # This file
```

## How to Run

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Terminal Application
```bash
python main.py
```

### 3. Run the Web Dashboard (Flask)
```bash
python app.py
```
Then open **http://127.0.0.1:5000** in your browser.

### 4. Terminal Menu Options
```
1. Load & Train Model        → Load CSV and train ML model
2. View Model Accuracy       → Display accuracy & classification report
3. View Dataset Statistics   → Show pass/fail counts and averages
4. Predict for Sample Input  → Enter student details and predict result
5. View Prediction History   → View past predictions from data.txt
6. Clear Prediction History  → Clear saved predictions
7. Exit
```

## Web Dashboard Features
The Flask-based web dashboard (`app.py` + `templates/dashboard.html`) provides a rich, interactive dark-themed UI with **5 pages**:

| Page | Description |
|------|-------------|
| **Dashboard** | Overview stats, Pass/Fail doughnut chart, Score bar chart, Gender distribution |
| **Train Model** | Select algorithm, one-click training, accuracy & classification report |
| **Predict** | Interactive form with sliders & dropdowns, instant prediction result |
| **Statistics** | Score histograms, Ethnicity/Education/Lunch/Test Prep charts |
| **History** | Prediction history table, trend charts |

### Web Dashboard API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Dashboard page |
| POST | `/api/train` | Train ML model |
| POST | `/api/predict` | Predict pass/fail for a sample |
| GET | `/api/history` | Get prediction history |
| POST | `/api/clear-history` | Clear prediction history |

## Sample Output
```
Logistic Regression Accuracy: 98.50%
Decision Tree Accuracy: 100.00%
```

## Technologies Used
- Python 3.x
- scikit-learn (Logistic Regression, Decision Tree)
- Flask (Web dashboard server)
- Chart.js (Interactive charts – CDN)
- NumPy (Numerical computations)
- CSV module (file handling)
- JSON (data persistence to data.txt)
