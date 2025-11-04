import os
from main import evaluate_exam

# Folder containing student exam papers
folder_path = "exam_papers"

# Iterate through each file in the folder
for filename in os.listdir(folder_path):
    if filename.endswith(".pdf"):
        filepath = os.path.join(folder_path, filename)
        print(f"Evaluating {filename}...")
        marks, feedback = evaluate_exam(filepath)
        print(f"Marks: {marks}")
        print(f"Feedback: {feedback}\n")
