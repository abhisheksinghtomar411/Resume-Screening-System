def calculate_ats_score(skills):

    total_skills = 20

    detected = len(skills)

    score = min(int((detected / total_skills) * 100), 100)

    return score