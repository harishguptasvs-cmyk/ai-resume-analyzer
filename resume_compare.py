import customtkinter as ctk
from tkinter import filedialog, messagebox
import PyPDF2
import docx

from nlp_processor import extract_skills
from ats_score import calculate_ats_score


def extract_text(file_path):
    text = ""

    if file_path.endswith(".pdf"):
        with open(file_path, "rb") as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                if page.extract_text():
                    text += page.extract_text()

    elif file_path.endswith(".docx"):
        doc = docx.Document(file_path)
        for para in doc.paragraphs:
            text += para.text

    return text


def open_compare():
    window = ctk.CTkToplevel()
    window.title("Resume Comparison")
    window.geometry("600x500")

    title = ctk.CTkLabel(window, text="Compare Two Resumes", font=("Arial", 22, "bold"))
    title.pack(pady=20)

    result_box = ctk.CTkTextbox(window, width=500, height=300)
    result_box.pack(pady=20)

    resume1 = {"path": None}
    resume2 = {"path": None}

    def upload_resume1():
        resume1["path"] = filedialog.askopenfilename(
            filetypes=[("Resume Files", "*.pdf *.docx")]
        )
        messagebox.showinfo("Upload", "Resume 1 Uploaded")

    def upload_resume2():
        resume2["path"] = filedialog.askopenfilename(
            filetypes=[("Resume Files", "*.pdf *.docx")]
        )
        messagebox.showinfo("Upload", "Resume 2 Uploaded")

    def compare_resumes():
        if not resume1["path"] or not resume2["path"]:
            messagebox.showerror("Error", "Upload both resumes first")
            return

        text1 = extract_text(resume1["path"])
        text2 = extract_text(resume2["path"])

        skills1 = extract_skills(text1)
        skills2 = extract_skills(text2)

        score1 = calculate_ats_score(skills1, text1)
        score2 = calculate_ats_score(skills2, text2)

        result_box.delete("1.0", "end")

        result_text = f"""
Resume 1 Score: {score1}
Resume 2 Score: {score2}
"""

        if score1 > score2:
            result_text += "\nBetter Resume: Resume 1"
        elif score2 > score1:
            result_text += "\nBetter Resume: Resume 2"
        else:
            result_text += "\nBoth resumes are equal"

        result_box.insert("end", result_text)

    btn1 = ctk.CTkButton(window, text="Upload Resume 1", command=upload_resume1)
    btn1.pack(pady=10)

    btn2 = ctk.CTkButton(window, text="Upload Resume 2", command=upload_resume2)
    btn2.pack(pady=10)

    compare_btn = ctk.CTkButton(window, text="Compare", command=compare_resumes)
    compare_btn.pack(pady=10)
