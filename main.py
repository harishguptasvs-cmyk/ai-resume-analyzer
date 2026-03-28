import customtkinter as ctk
from analyzer import open_analyzer
from resume_builder import open_builder
from job_skills import open_job_skills
from interview_questions import open_interview_questions
from resume_compare import open_compare

# Appearance
ctk.set_appearance_mode("light")     # light / dark
ctk.set_default_color_theme("blue")

# Main Window
app = ctk.CTk()
app.title("AI Resume Platform")
app.geometry("900x600")


# ---------- TITLE ----------
title_label = ctk.CTkLabel(
    app,
    text="AI Resume Analyzer & Builder",
    font=("Arial", 28, "bold")
)
title_label.pack(pady=30)


subtitle_label = ctk.CTkLabel(
    app,
    text="Smart Career Assistance Platform",
    font=("Arial", 16)
)
subtitle_label.pack(pady=5)


# ---------- BUTTON FUNCTIONS (PLACEHOLDERS) ----------

def analyze_resume():
    open_analyzer()


def build_resume():
    open_builder()

def job_skills():
    open_job_skills()


def compare_resumes():
    open_compare()


def interview_questions():
    open_interview_questions()


# ---------- BUTTON FRAME ----------
button_frame = ctk.CTkFrame(app)
button_frame.pack(pady=40)


# Buttons
btn1 = ctk.CTkButton(button_frame, text="Analyze Resume",
                     width=200, height=50,
                     command=analyze_resume)
btn1.grid(row=0, column=0, padx=20, pady=20)

btn2 = ctk.CTkButton(button_frame, text="Build Resume",
                     width=200, height=50,
                     command=build_resume)
btn2.grid(row=0, column=1, padx=20, pady=20)

btn3 = ctk.CTkButton(button_frame, text="Job Skills",
                     width=200, height=50,
                     command=job_skills)
btn3.grid(row=1, column=0, padx=20, pady=20)

btn4 = ctk.CTkButton(button_frame, text="Compare Resumes",
                     width=200, height=50,
                     command=compare_resumes)
btn4.grid(row=1, column=1, padx=20, pady=20)

btn5 = ctk.CTkButton(button_frame, text="Interview Questions",
                     width=200, height=50,
                     command=interview_questions)
btn5.grid(row=2, column=0, columnspan=2, padx=20, pady=20)


# Run App
app.mainloop()
