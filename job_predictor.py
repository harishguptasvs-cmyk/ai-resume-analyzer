def predict_job(skills):
    job_roles = {
        "Data Scientist": ["python", "machine learning", "data science", "pandas", "numpy"],
        "Software Developer": ["java", "c++", "sql", "git"],
        "Web Developer": ["html", "css", "javascript", "react"],
        "AI Engineer": ["python", "deep learning", "tensorflow"],
        "Data Analyst": ["excel", "sql", "pandas"]
    }

    scores = {}

    for job, req_skills in job_roles.items():
        match_count = 0

        for skill in skills:
            if skill in req_skills:
                match_count += 1

        scores[job] = match_count

    predicted_job = max(scores, key=scores.get)

    return predicted_job
