import os
from process_exam_paper import extract_text_from_pdf

def get_reference_answer(folder_path):
    reference_text = ""
    for file in os.listdir(folder_path):
        if file.endswith(".pdf"):
            reference_text = extract_text_from_pdf(os.path.join(folder_path, file))
            break
    return reference_text
