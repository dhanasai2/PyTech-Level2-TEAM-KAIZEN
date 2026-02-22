"""
main.py - Pass/Fail Predictor
Menu-driven terminal application for predicting student pass/fail
outcomes using Machine Learning (Logistic Regression / Decision Tree).
"""

from model import PassFailPredictor


def print_header():
    """Print the application header."""
    print("\n" + "=" * 55)
    print("       STUDENT PASS/FAIL PREDICTOR")
    print("       (ML Classification Project)")
    print("=" * 55)


def print_menu():
    """Display the main menu."""
    print("\n┌─────────────────────────────────────┐")
    print("│          MAIN MENU                  │")
    print("├─────────────────────────────────────┤")
    print("│  1. Load & Train Model              │")
    print("│  2. View Model Accuracy             │")
    print("│  3. View Dataset Statistics          │")
    print("│  4. Predict for Sample Input        │")
    print("│  5. View Prediction History         │")
    print("│  6. Clear Prediction History        │")
    print("│  7. Exit                            │")
    print("└─────────────────────────────────────┘")


def get_choice(prompt, valid_range):
    """Get a validated integer choice from the user."""
    while True:
        try:
            choice = int(input(prompt))
            if choice in valid_range:
                return choice
            print(f"  ✗ Please enter a number between {min(valid_range)} and {max(valid_range)}.")
        except ValueError:
            print("  ✗ Invalid input. Please enter a number.")


def load_and_train(predictor):
    """Load dataset and train the ML model."""
    print("\n── Load & Train Model ──────────────────────────────")

    try:
        count = predictor.load_data()
        print(f"  ✓ Loaded {count} student records from dataset.")
    except (FileNotFoundError, ValueError) as e:
        print(f"  ✗ Error loading data: {e}")
        return

    print("\n  Choose algorithm:")
    print("    1. Logistic Regression")
    print("    2. Decision Tree")
    algo_choice = get_choice("  Enter choice (1-2): ", range(1, 3))

    algorithm = "logistic" if algo_choice == 1 else "tree"

    print(f"\n  Training {('Logistic Regression' if algo_choice == 1 else 'Decision Tree')}...")
    try:
        accuracy = predictor.train(algorithm=algorithm)
        print(f"  ✓ Model trained successfully!")
        print(f"  ✓ Accuracy: {accuracy * 100:.2f}%")
        print(f"\n  Classification Report:")
        print("  " + predictor.report.replace("\n", "\n  "))
    except Exception as e:
        print(f"  ✗ Training failed: {e}")


def view_accuracy(predictor):
    """Display model accuracy and training details."""
    print("\n── Model Accuracy ─────────────────────────────────")

    if predictor.is_trained:
        print(f"  Model        : {predictor.model_name}")
        print(f"  Accuracy     : {predictor.accuracy * 100:.2f}%")
        print(f"  Train Samples: {len(predictor.X_train)}")
        print(f"  Test Samples : {len(predictor.X_test)}")
        print(f"\n  Classification Report:")
        print("  " + predictor.report.replace("\n", "\n  "))
    else:
        # Try loading from data.txt
        info = predictor.get_training_info()
        if info:
            print(f"  Model        : {info['model_name']}")
            print(f"  Accuracy     : {info['accuracy'] * 100:.2f}%")
            print(f"  Train Samples: {info['train_samples']}")
            print(f"  Test Samples : {info['test_samples']}")
            print(f"  Trained at   : {info['timestamp']}")
            print(f"\n  Classification Report:")
            print("  " + info["classification_report"].replace("\n", "\n  "))
        else:
            print("  ✗ No model has been trained yet.")
            print("  → Please select option 1 to train the model first.")


def view_statistics(predictor):
    """Display dataset statistics."""
    print("\n── Dataset Statistics ──────────────────────────────")

    if not predictor.raw_data:
        try:
            predictor.load_data()
        except (FileNotFoundError, ValueError) as e:
            print(f"  ✗ Error: {e}")
            return

    stats = predictor.get_dataset_stats()
    print(f"  Total Students    : {stats['total_students']}")
    print(f"  Pass Count        : {stats['pass_count']} ({stats['pass_percentage']}%)")
    print(f"  Fail Count        : {stats['fail_count']} ({100 - stats['pass_percentage']}%)")
    print(f"  Avg Math Score    : {stats['avg_math']}")
    print(f"  Avg Reading Score : {stats['avg_reading']}")
    print(f"  Avg Writing Score : {stats['avg_writing']}")
    print(f"  Pass Threshold    : > {predictor.PASS_THRESHOLD} in all subjects")


def predict_sample(predictor):
    """Get user input and predict Pass/Fail."""
    print("\n── Predict for Sample Input ────────────────────────")

    if not predictor.is_trained:
        print("  ✗ Model not trained in this session.")
        print("  → Please select option 1 to train the model first.")
        return

    options = predictor.get_valid_options()

    # ── Gender ──
    print("\n  Gender options:")
    gender_opts = options["gender"]
    for i, opt in enumerate(gender_opts, 1):
        print(f"    {i}. {opt}")
    idx = get_choice(f"  Select gender (1-{len(gender_opts)}): ", range(1, len(gender_opts) + 1))
    gender = gender_opts[idx - 1]

    # ── Race/Ethnicity ──
    print("\n  Race/Ethnicity options:")
    ethnicity_opts = options["race/ethnicity"]
    for i, opt in enumerate(ethnicity_opts, 1):
        print(f"    {i}. {opt}")
    idx = get_choice(f"  Select race/ethnicity (1-{len(ethnicity_opts)}): ", range(1, len(ethnicity_opts) + 1))
    ethnicity = ethnicity_opts[idx - 1]

    # ── Parental Education ──
    print("\n  Parental Education options:")
    edu_opts = options["parental level of education"]
    for i, opt in enumerate(edu_opts, 1):
        print(f"    {i}. {opt}")
    idx = get_choice(f"  Select education (1-{len(edu_opts)}): ", range(1, len(edu_opts) + 1))
    parent_edu = edu_opts[idx - 1]

    # ── Lunch ──
    print("\n  Lunch options:")
    lunch_opts = options["lunch"]
    for i, opt in enumerate(lunch_opts, 1):
        print(f"    {i}. {opt}")
    idx = get_choice(f"  Select lunch type (1-{len(lunch_opts)}): ", range(1, len(lunch_opts) + 1))
    lunch = lunch_opts[idx - 1]

    # ── Test Preparation ──
    print("\n  Test Preparation Course options:")
    prep_opts = options["test preparation course"]
    for i, opt in enumerate(prep_opts, 1):
        print(f"    {i}. {opt}")
    idx = get_choice(f"  Select test prep (1-{len(prep_opts)}): ", range(1, len(prep_opts) + 1))
    test_prep = prep_opts[idx - 1]

    # ── Scores ──
    print()
    math = get_score("  Enter Math Score (0-100): ")
    reading = get_score("  Enter Reading Score (0-100): ")
    writing = get_score("  Enter Writing Score (0-100): ")

    try:
        result = predictor.predict_sample(
            gender=gender,
            ethnicity=ethnicity,
            parent_edu=parent_edu,
            lunch=lunch,
            test_prep=test_prep,
            math=math,
            reading=reading,
            writing=writing,
        )

        print("\n  ┌───────────────────────────────────┐")
        print(f"  │  PREDICTION RESULT: {result['result']:>4s}          │")
        print("  ├───────────────────────────────────┤")
        print(f"  │  Math Score    : {result['scores']['math']:<3d}              │")
        print(f"  │  Reading Score : {result['scores']['reading']:<3d}              │")
        print(f"  │  Writing Score : {result['scores']['writing']:<3d}              │")
        print("  └───────────────────────────────────┘")
        print(f"  Result saved to data.txt at {result['timestamp']}")
    except ValueError as e:
        print(f"  ✗ Error: {e}")


def get_score(prompt):
    """Get a validated score (0-100) from the user."""
    while True:
        try:
            score = int(input(prompt))
            if 0 <= score <= 100:
                return score
            print("  ✗ Score must be between 0 and 100.")
        except ValueError:
            print("  ✗ Invalid input. Please enter a number.")


def view_history(predictor):
    """Display prediction history from data.txt."""
    print("\n── Prediction History ──────────────────────────────")

    history = predictor.get_prediction_history()
    if not history:
        print("  No predictions recorded yet.")
        return

    print(f"  Total Predictions: {len(history)}\n")
    print(f"  {'#':<4} {'Result':<8} {'Math':<6} {'Read':<6} {'Write':<6} {'Timestamp'}")
    print("  " + "-" * 55)

    for i, pred in enumerate(history, 1):
        scores = pred.get("scores", {})
        print(
            f"  {i:<4} {pred['result']:<8} "
            f"{scores.get('math', 'N/A'):<6} "
            f"{scores.get('reading', 'N/A'):<6} "
            f"{scores.get('writing', 'N/A'):<6} "
            f"{pred.get('timestamp', 'N/A')}"
        )


def clear_history(predictor):
    """Clear all prediction history."""
    print("\n── Clear Prediction History ────────────────────────")
    confirm = input("  Are you sure? (yes/no): ").strip().lower()
    if confirm in ("yes", "y"):
        predictor.clear_history()
        print("  ✓ Prediction history cleared.")
    else:
        print("  ✗ Cancelled.")


def main():
    """Main application entry point."""
    print_header()
    predictor = PassFailPredictor()

    while True:
        print_menu()
        choice = get_choice("\n  Enter your choice (1-7): ", range(1, 8))

        if choice == 1:
            load_and_train(predictor)
        elif choice == 2:
            view_accuracy(predictor)
        elif choice == 3:
            view_statistics(predictor)
        elif choice == 4:
            predict_sample(predictor)
        elif choice == 5:
            view_history(predictor)
        elif choice == 6:
            clear_history(predictor)
        elif choice == 7:
            print("\n  Thank you for using Pass/Fail Predictor!")
            print("  Goodbye!\n")
            break


if __name__ == "__main__":
    main()
