import os

# Define expected files and folders
expected_paths = [
    "main.py",
    "deep_learning_model.py",
    "bert_fine_tune.py",
    "generate_report.py",
    "batch_evaluation.py",
    "frontend.py",
    "dashboard.py",
    "config.json",
    "database_setup.py",
    "train_models.py",
    "process_exam_paper.py",
    "fetch_reference_answers.py",
    "README.md",

    "models/svm_model.pkl",
    "models/random_forest_model.pkl",
    "models/neural_model.h5",
    "models/fine_tuned_bert/",

    "exam_papers/",
    "correct_answers/",
    "results/"
]

missing = []
for path in expected_paths:
    if not os.path.exists(path):
        missing.append(path)

# Output results
if not missing:
    print("✅ All expected files and folders are present.")
else:
    print("❌ Missing files or folders:")
    for item in missing:
        print("   -", item)
