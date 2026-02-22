"""
app.py - PassFail Predictor Web Dashboard
Flask-based web application with a rich HTML/CSS dashboard for
training ML models, making predictions, and visualizing statistics.
"""

import os
import sys
import json
from flask import Flask, render_template, request, jsonify

# Ensure we can import model.py from the same directory
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from model import PassFailPredictor

app = Flask(__name__, template_folder="templates")
app.secret_key = os.environ.get("SECRET_KEY", "passfail-predictor-dev-key")

# Global predictor instance
predictor = PassFailPredictor()
_data_loaded = False

def _ensure_data():
    """Load dataset if not already loaded."""
    global _data_loaded
    if not _data_loaded:
        try:
            predictor.load_data()
            _data_loaded = True
        except Exception:
            _data_loaded = False
    return _data_loaded


# ── Routes ──────────────────────────────────────────────────────────────

@app.route("/")
def dashboard():
    """Main dashboard page."""
    _ensure_data()

    stats = None
    training_info = predictor.get_training_info()
    history = predictor.get_prediction_history()
    gender_data = {"male": 0, "female": 0}
    ethnicity_data = {}
    education_data = {}
    lunch_data = {"standard": 0, "free/reduced": 0}
    prep_data = {"completed": 0, "none": 0}
    score_distributions = {"math": [], "reading": [], "writing": []}

    if _data_loaded:
        stats = predictor.get_dataset_stats()

        for row in predictor.raw_data:
            # Gender
            g = row["gender"]
            gender_data[g] = gender_data.get(g, 0) + 1

            # Ethnicity
            e = row["race/ethnicity"]
            ethnicity_data[e] = ethnicity_data.get(e, 0) + 1

            # Education
            ed = row["parental level of education"]
            education_data[ed] = education_data.get(ed, 0) + 1

            # Lunch
            l_val = row["lunch"]
            lunch_data[l_val] = lunch_data.get(l_val, 0) + 1

            # Test prep
            tp = row["test preparation course"]
            prep_data[tp] = prep_data.get(tp, 0) + 1

            # Score distributions
            score_distributions["math"].append(int(row["math score"]))
            score_distributions["reading"].append(int(row["reading score"]))
            score_distributions["writing"].append(int(row["writing score"]))

    return render_template("dashboard.html",
        stats=stats,
        training_info=training_info,
        history=history,
        gender_data=json.dumps(gender_data),
        ethnicity_data=json.dumps(dict(sorted(ethnicity_data.items()))),
        education_data=json.dumps(dict(sorted(education_data.items(), key=lambda x: x[1], reverse=True))),
        lunch_data=json.dumps(lunch_data),
        prep_data=json.dumps(prep_data),
        score_distributions=json.dumps(score_distributions),
        data_loaded=_data_loaded,
    )


@app.route("/api/train", methods=["POST"])
def api_train():
    """Train the ML model."""
    if not _ensure_data():
        return jsonify({"error": "Dataset not loaded. Check StudentsPerformance.csv."}), 400

    data = request.get_json()
    algorithm = data.get("algorithm", "logistic")

    try:
        accuracy = predictor.train(algorithm=algorithm)
        return jsonify({
            "success": True,
            "model_name": predictor.model_name,
            "accuracy": round(accuracy * 100, 2),
            "train_samples": len(predictor.X_train),
            "test_samples": len(predictor.X_test),
            "report": predictor.report,
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/predict", methods=["POST"])
def api_predict():
    """Predict pass/fail for a sample."""
    if not predictor.is_trained:
        return jsonify({"error": "Model not trained yet. Train the model first."}), 400

    data = request.get_json()
    try:
        math = int(data.get("math", 0))
        reading = int(data.get("reading", 0))
        writing = int(data.get("writing", 0))

        for score, name in [(math, "Math"), (reading, "Reading"), (writing, "Writing")]:
            if not 0 <= score <= 100:
                return jsonify({"error": f"{name} score must be 0-100."}), 400

        result = predictor.predict_sample(
            gender=data.get("gender", "male"),
            ethnicity=data.get("ethnicity", "group C"),
            parent_edu=data.get("parent_edu", "some college"),
            lunch=data.get("lunch", "standard"),
            test_prep=data.get("test_prep", "none"),
            math=math, reading=reading, writing=writing,
        )
        return jsonify({"success": True, **result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/history")
def api_history():
    """Get prediction history."""
    return jsonify(predictor.get_prediction_history())


@app.route("/api/clear-history", methods=["POST"])
def api_clear_history():
    """Clear prediction history."""
    predictor.clear_history()
    return jsonify({"success": True})


# ── Entry Point ─────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("\n  ╔══════════════════════════════════════════╗")
    print("  ║   PassFail Predictor — Web Dashboard     ║")
    print("  ║   Open: http://127.0.0.1:5000            ║")
    print("  ╚══════════════════════════════════════════╝\n")
    app.run(debug=True, port=5000)
