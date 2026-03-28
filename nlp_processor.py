import re

# Skill database
SKILLS_DB = [
    "python", "java", "c++", "machine learning", "deep learning",
    "data science", "sql", "mysql", "pandas", "numpy",
    "tensorflow", "html", "css", "javascript", "react",
    "node", "django", "flask", "git", "excel"
]


def preprocess_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text


def extract_skills(text):
    clean_text = preprocess_text(text)

    detected = []

    for skill in SKILLS_DB:
        if skill in clean_text:
            detected.append(skill)

    return list(set(detected))
