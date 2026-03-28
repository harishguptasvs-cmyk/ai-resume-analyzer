def calculate_ats_score(skills, text):
    score = 0

    # Skill Score (max 50)
    skill_count = len(skills)
    score += min(skill_count * 5, 50)

    # Section Score (max 30)
    sections = ["education", "skills", "project", "experience", "certification"]
    section_score = 0

    text_lower = text.lower()

    for sec in sections:
        if sec in text_lower:
            section_score += 6

    score += section_score

    # Keyword Score (max 20)
    keywords = ["developed", "implemented", "designed", "achieved"]
    keyword_score = 0

    for word in keywords:
        if word in text_lower:
            keyword_score += 5

    score += min(keyword_score, 20)

    return min(score, 100)
