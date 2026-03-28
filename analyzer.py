import customtkinter as ctk
from tkinter import filedialog, messagebox
import PyPDF2
import docx

from nlp_processor import extract_skills
from ats_score import calculate_ats_score
from job_predictor import predict_job
from recommendation_engine import get_recommendations


def extract_text_from_pdf(file_path):
    text = ""
    with open(file_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            if page.extract_text():
                text += page.extract_text() + "\n"
    return text


def extract_text_from_docx(file_path):
    doc = docx.Document(file_path)
    text = ""
    for para in doc.paragraphs:
        text += para.text + "\n"
    return text


def open_analyzer():
    window = ctk.CTkToplevel()
    window.title("Resume Analyzer")
    window.geometry("800x600")

    title = ctk.CTkLabel(window, text="Upload Resume", font=("Arial", 22, "bold"))
    title.pack(pady=20)

    text_box = ctk.CTkTextbox(window, width=700, height=400)
    text_box.pack(pady=20)

    def upload_resume():
        file_path = filedialog.askopenfilename(
            filetypes=[("Resume Files", "*.pdf *.docx")]
        )

        if not file_path:
            return

        try:
            # Extract Text
            if file_path.endswith(".pdf"):
                text = extract_text_from_pdf(file_path)
            elif file_path.endswith(".docx"):
                text = extract_text_from_docx(file_path)
            else:
                messagebox.showerror("Error", "Unsupported file format")
                return

            text_box.delete("1.0", "end")
            text_box.insert("end", text)

            # Skill Detection
            skills = extract_skills(text)
            skill_text = "\n\nDetected Skills:\n" + ", ".join(skills)
            text_box.insert("end", skill_text)

            # ATS Score
            score = calculate_ats_score(skills, text)
            score_text = f"\n\nATS Score: {score} / 100"
            text_box.insert("end", score_text)

            # Job Prediction
            job = predict_job(skills)
            job_text = f"\n\nPredicted Job Role: {job}"
            text_box.insert("end", job_text)

            # Recommendations
            missing_skills, suggestions = get_recommendations(job, skills, text)

            missing_text = "\n\nMissing Skills:\n" + ", ".join(missing_skills)
            text_box.insert("end", missing_text)

            suggestion_text = "\n\nSuggestions:\n" + "\n".join(suggestions)
            text_box.insert("end", suggestion_text)

        except Exception as e:
            messagebox.showerror("Error", str(e))

    upload_btn = ctk.CTkButton(window, text="Upload Resume", command=upload_resume)
    upload_btn.pack(pady=10)
