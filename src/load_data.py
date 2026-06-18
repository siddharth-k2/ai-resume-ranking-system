import os
from src.pdf_parser import extract_text_from_pdf

def read_file(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()

def load_resumes(folder):

    resumes = {}

    for file in os.listdir(folder):

        if file.endswith(".pdf"):

            path = os.path.join(folder, file)

            resumes[file] = extract_text_from_pdf(path)

    return resumes