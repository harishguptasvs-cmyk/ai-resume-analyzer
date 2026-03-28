def get_recommendations(predicted_job, skills, text):

    job_requirements = {
        "Data Scientist": ["python", "machine learning", "statistics", "pandas", "numpy"],
        "Software Developer": ["java", "c++", "sql", "git"],
        "Web Developer": ["html", "css", "javascript", "react"],
        "AI Engineer": ["python", "deep learning", "tensorflow"],
        "Data Analyst": ["excel", "sql", "pandas"]
    }

    suggestions = []
    missing_skills = []

    required = job_requirements.get(predicted_job, [])

    # Missing Skills
    for skill in required:
        if skill not in skills:
            missing_skills.append(skill)

    # Resume Improvement Suggestions
    text_lower = text.lower()

    if "project" not in text_lower:
        suggestions.append("Add project section")

    if "experience" not in text_lower:
        suggestions.append("Include experience or internship")

    if "certification" not in text_lower:
        suggestions.append("Add certifications")

    if len(skills) < 5:
        suggestions.append("Add more technical skills")

    return missing_skills, suggestions
