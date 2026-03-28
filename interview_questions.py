import customtkinter as ctk

question_bank = {
    "python": [
        "What is list comprehension?",
        "What is the difference between list and tuple?",
        "Explain Python decorators."
    ],
    "machine learning": [
        "What is overfitting?",
        "What is supervised vs unsupervised learning?",
        "Explain bias-variance tradeoff."
    ],
    "sql": [
        "What is a JOIN?",
        "Difference between WHERE and HAVING?",
        "What is normalization?"
    ],
    "java": [
        "What is OOP?",
        "Explain inheritance in Java.",
        "What is JVM?"
    ],
    "html": [
        "What is semantic HTML?",
        "Difference between div and span?"
    ]
}


def open_interview_questions():
    window = ctk.CTkToplevel()
    window.title("Interview Questions")
    window.geometry("600x500")

    title = ctk.CTkLabel(window, text="Interview Question Generator", font=("Arial", 22, "bold"))
    title.pack(pady=20)

    skill_entry = ctk.CTkEntry(window, placeholder_text="Enter Skill")
    skill_entry.pack(pady=10)

    result_box = ctk.CTkTextbox(window, width=500, height=300)
    result_box.pack(pady=20)

    def generate_questions():
        skill = skill_entry.get().lower()

        result_box.delete("1.0", "end")

        if skill in question_bank:
            questions = question_bank[skill]

            result_text = f"Interview Questions for {skill.title()}:\n\n"

            for q in questions:
                result_text += f"• {q}\n"

            result_box.insert("end", result_text)

        else:
            result_box.insert("end", "No questions available for this skill.")

    btn = ctk.CTkButton(window, text="Generate Questions", command=generate_questions)
    btn.pack(pady=10)
