import customtkinter as ctk

job_database = {
    "Data Scientist": ["Python", "Machine Learning", "Statistics", "Pandas", "NumPy"],
    "Software Developer": ["Java", "C++", "SQL", "Git", "OOP"],
    "Web Developer": ["HTML", "CSS", "JavaScript", "React", "Node.js"],
    "AI Engineer": ["Python", "Deep Learning", "TensorFlow", "PyTorch"],
    "Data Analyst": ["Excel", "SQL", "Pandas", "Data Visualization"]
}


def open_job_skills():
    window = ctk.CTkToplevel()
    window.title("Job Skill Search")
    window.geometry("600x500")

    title = ctk.CTkLabel(window, text="Search Job Skills", font=("Arial", 22, "bold"))
    title.pack(pady=20)

    job_entry = ctk.CTkEntry(window, placeholder_text="Enter Job Role")
    job_entry.pack(pady=10)

    result_box = ctk.CTkTextbox(window, width=500, height=250)
    result_box.pack(pady=20)

    def search_job():
        job = job_entry.get()

        result_box.delete("1.0", "end")

        if job in job_database:
            skills = job_database[job]

            result_text = f"Required Skills for {job}:\n\n"

            for skill in skills:
                result_text += f"• {skill}\n"

            result_box.insert("end", result_text)

        else:
            result_box.insert("end", "Job role not found in database.")

    search_btn = ctk.CTkButton(window, text="Search", command=search_job)
    search_btn.pack(pady=10)
