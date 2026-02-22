"""
model.py - Pass/Fail Predictor
Contains the PassFailPredictor class with ML logic for predicting
student pass/fail outcomes using the Student Performance Dataset.
"""

import csv
import os
import json
from datetime import datetime

# ── ML imports ──────────────────────────────────────────────────────────
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report


class PassFailPredictor:
    """
    Machine Learning model for predicting whether a student will
    pass or fail based on demographic and score features.

    Pass condition: ALL three scores (math, reading, writing) > 40
    """

    PASS_THRESHOLD = 40
    DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.txt")
    CSV_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "StudentsPerformance.csv")

    # Feature columns (categorical) and score columns
    CATEGORICAL_COLS = [
        "gender",
        "race/ethnicity",
        "parental level of education",
        "lunch",
        "test preparation course",
    ]
    SCORE_COLS = ["math score", "reading score", "writing score"]

    def __init__(self):
        """Initialize the predictor with empty state."""
        self.raw_data = []           # list of dicts from CSV
        self.headers = []            # CSV column headers
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None
        self.model = None
        self.model_name = ""
        self.accuracy = 0.0
        self.report = ""
        self.label_encoders = {}     # column_name -> LabelEncoder
        self.is_trained = False

    # ── Data Loading ────────────────────────────────────────────────────

    def load_data(self):
        """
        Load the StudentsPerformance.csv file and return the number
        of records loaded.
        """
        if not os.path.exists(self.CSV_FILE):
            raise FileNotFoundError(
                f"Dataset not found: {self.CSV_FILE}\n"
                "Please place StudentsPerformance.csv in the project folder."
            )

        with open(self.CSV_FILE, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            self.headers = reader.fieldnames
            self.raw_data = list(reader)

        if not self.raw_data:
            raise ValueError("The dataset is empty.")

        return len(self.raw_data)

    # ── Preprocessing ───────────────────────────────────────────────────

    def _create_target(self, row):
        """Return 1 (Pass) if ALL three scores > 40, else 0 (Fail)."""
        try:
            math = int(row["math score"])
            reading = int(row["reading score"])
            writing = int(row["writing score"])
            return 1 if (math > self.PASS_THRESHOLD and
                         reading > self.PASS_THRESHOLD and
                         writing > self.PASS_THRESHOLD) else 0
        except (ValueError, KeyError):
            return 0

    def preprocess(self):
        """
        Encode categorical features, extract numeric scores,
        create the target column, and return (X, y) as lists.
        """
        if not self.raw_data:
            raise RuntimeError("No data loaded. Call load_data() first.")

        self.label_encoders = {}
        X = []
        y = []

        # Fit label encoders on full data first
        for col in self.CATEGORICAL_COLS:
            le = LabelEncoder()
            le.fit([row[col] for row in self.raw_data])
            self.label_encoders[col] = le

        for row in self.raw_data:
            features = []
            # Encode categorical features
            for col in self.CATEGORICAL_COLS:
                encoded = self.label_encoders[col].transform([row[col]])[0]
                features.append(encoded)
            # Add numeric score features
            for col in self.SCORE_COLS:
                features.append(int(row[col]))
            X.append(features)
            y.append(self._create_target(row))

        return X, y

    # ── Training ────────────────────────────────────────────────────────

    def train(self, algorithm="logistic"):
        """
        Preprocess data, split 80/20, and train the chosen model.

        Parameters
        ----------
        algorithm : str
            'logistic' for Logistic Regression,
            'tree' for Decision Tree Classifier.

        Returns
        -------
        float : accuracy on the test set
        """
        X, y = self.preprocess()

        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X, y, test_size=0.20, random_state=42
        )

        if algorithm == "logistic":
            self.model = LogisticRegression(max_iter=1000, random_state=42)
            self.model_name = "Logistic Regression"
        elif algorithm == "tree":
            self.model = DecisionTreeClassifier(random_state=42)
            self.model_name = "Decision Tree"
        else:
            raise ValueError(f"Unknown algorithm: {algorithm}")

        self.model.fit(self.X_train, self.y_train)
        predictions = self.model.predict(self.X_test)

        self.accuracy = accuracy_score(self.y_test, predictions)
        self.report = classification_report(
            self.y_test, predictions, target_names=["Fail", "Pass"]
        )
        self.is_trained = True

        # Persist training results to data.txt
        self._save_training_info()

        return self.accuracy

    # ── Prediction ──────────────────────────────────────────────────────

    def predict_sample(self, gender, ethnicity, parent_edu, lunch,
                       test_prep, math, reading, writing):
        """
        Predict Pass/Fail for a single student sample.

        Returns
        -------
        dict : { 'result': 'Pass'/'Fail', 'scores': {...}, 'features': {...} }
        """
        if not self.is_trained:
            raise RuntimeError("Model is not trained yet. Train the model first.")

        features = []
        input_map = {
            "gender": gender,
            "race/ethnicity": ethnicity,
            "parental level of education": parent_edu,
            "lunch": lunch,
            "test preparation course": test_prep,
        }

        for col in self.CATEGORICAL_COLS:
            val = input_map[col]
            try:
                encoded = self.label_encoders[col].transform([val])[0]
            except ValueError:
                valid = list(self.label_encoders[col].classes_)
                raise ValueError(
                    f"Invalid value '{val}' for '{col}'.\n"
                    f"Valid options: {valid}"
                )
            features.append(encoded)

        features.extend([int(math), int(reading), int(writing)])

        prediction = self.model.predict([features])[0]
        result = "Pass" if prediction == 1 else "Fail"

        # Build result dict
        result_dict = {
            "result": result,
            "scores": {
                "math": int(math),
                "reading": int(reading),
                "writing": int(writing),
            },
            "features": input_map,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }

        # Save to prediction history in data.txt
        self._save_prediction(result_dict)

        return result_dict

    # ── Dataset Statistics ──────────────────────────────────────────────

    def get_dataset_stats(self):
        """Return basic statistics about the loaded dataset."""
        if not self.raw_data:
            raise RuntimeError("No data loaded. Call load_data() first.")

        total = len(self.raw_data)
        pass_count = sum(1 for row in self.raw_data if self._create_target(row) == 1)
        fail_count = total - pass_count

        math_scores = [int(r["math score"]) for r in self.raw_data]
        reading_scores = [int(r["reading score"]) for r in self.raw_data]
        writing_scores = [int(r["writing score"]) for r in self.raw_data]

        return {
            "total_students": total,
            "pass_count": pass_count,
            "fail_count": fail_count,
            "pass_percentage": round(pass_count / total * 100, 2),
            "avg_math": round(sum(math_scores) / total, 2),
            "avg_reading": round(sum(reading_scores) / total, 2),
            "avg_writing": round(sum(writing_scores) / total, 2),
        }

    def get_valid_options(self):
        """Return valid input options for each categorical feature."""
        if not self.label_encoders:
            raise RuntimeError("Model not trained. Train first to see options.")
        return {
            col: list(self.label_encoders[col].classes_)
            for col in self.CATEGORICAL_COLS
        }

    # ── File Handling (data.txt) ────────────────────────────────────────

    def _load_data_file(self):
        """Load existing data.txt content or return default structure."""
        if os.path.exists(self.DATA_FILE):
            try:
                with open(self.DATA_FILE, "r", encoding="utf-8") as f:
                    return json.loads(f.read())
            except (json.JSONDecodeError, IOError):
                pass
        return {"training_info": None, "predictions": []}

    def _save_data_file(self, data):
        """Write data dict to data.txt as JSON."""
        with open(self.DATA_FILE, "w", encoding="utf-8") as f:
            f.write(json.dumps(data, indent=2))

    def _save_training_info(self):
        """Save model training results to data.txt."""
        data = self._load_data_file()
        data["training_info"] = {
            "model_name": self.model_name,
            "accuracy": round(self.accuracy, 4),
            "train_samples": len(self.X_train),
            "test_samples": len(self.X_test),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "classification_report": self.report,
        }
        self._save_data_file(data)

    def _save_prediction(self, prediction_dict):
        """Append a prediction result to data.txt."""
        data = self._load_data_file()
        data["predictions"].append(prediction_dict)
        self._save_data_file(data)

    def get_prediction_history(self):
        """Return list of past predictions from data.txt."""
        data = self._load_data_file()
        return data.get("predictions", [])

    def get_training_info(self):
        """Return saved training info from data.txt."""
        data = self._load_data_file()
        return data.get("training_info", None)

    def clear_history(self):
        """Clear all prediction history from data.txt."""
        data = self._load_data_file()
        data["predictions"] = []
        self._save_data_file(data)
        return True
