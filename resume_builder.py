import customtkinter as ctk
from tkinter import messagebox
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas


def generate_pdf(name, email, phone, skills, education, projects):
    file_name = f"{name}_Resume.pdf"

    c = canvas.Canvas(file_name, pagesize=letter)

    y = 750

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, y, name)

    y -= 30
    c.setFont("Helvetica", 12)
    c.drawString(50, y, f"Email: {email}")
    y -= 20
    c.drawString(50, y, f"Phone: {phone}")

    y -= 30
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "Skills")
    y -= 20
    c.setFont("Helvetica", 12)
    c.drawString(50, y, skills)

    y -= 30
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "Education")
    y -= 20
    c.setFont("Helvetica", 12)
    c.drawString(50, y, education)

    y -= 30
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "Projects")
    y -= 20
    c.setFont("Helvetica", 12)
    c.drawString(50, y, projects)

    c.save()

    return file_name


def open_builder():
    window = ctk.CTkToplevel()
    window.title("Resume Builder")
    window.geometry("600x600")

    title = ctk.CTkLabel(window, text="Build Your Resume", font=("Arial", 22, "bold"))
    title.pack(pady=20)

    name_entry = ctk.CTkEntry(window, placeholder_text="Full Name")
    name_entry.pack(pady=10)

    email_entry = ctk.CTkEntry(window, placeholder_text="Email")
    email_entry.pack(pady=10)

    phone_entry = ctk.CTkEntry(window, placeholder_text="Phone")
    phone_entry.pack(pady=10)

    skills_entry = ctk.CTkEntry(window, placeholder_text="Skills")
    skills_entry.pack(pady=10)

    education_entry = ctk.CTkEntry(window, placeholder_text="Education")
    education_entry.pack(pady=10)

    projects_entry = ctk.CTkEntry(window, placeholder_text="Projects")
    projects_entry.pack(pady=10)

    def create_resume():
        name = name_entry.get()
        email = email_entry.get()
        phone = phone_entry.get()
        skills = skills_entry.get()
        education = education_entry.get()
        projects = projects_entry.get()

        if not name:
            messagebox.showerror("Error", "Name required")
            return

        file_name = generate_pdf(name, email, phone, skills, education, projects)

        messagebox.showinfo("Success", f"Resume Created: {file_name}")

    generate_btn = ctk.CTkButton(window, text="Generate Resume", command=create_resume)
    generate_btn.pack(pady=20)
