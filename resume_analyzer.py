def analyze_resume(skills):

    skills = [skill.lower() for skill in skills]

    suggestions = []

    required_skills = {
        "Machine Learning Engineer": [
            "python",
            "machine learning",
            "pandas",
            "numpy",
            "scikit-learn",
            "sql"
        ],
        "Data Analyst": [
            "python",
            "sql",
            "excel",
            "power bi",
            "pandas"
        ],
        "Frontend Developer": [
            "html",
            "css",
            "javascript",
            "react"
        ]
    }

    all_required = []

    for value in required_skills.values():
        all_required.extend(value)

    all_required = list(set(all_required))

    missing = []

    for skill in all_required:
        if skill not in skills:
            missing.append(skill)

    if len(skills) < 5:
        suggestions.append("Add more technical skills.")

    if "sql" not in skills:
        suggestions.append("Learn SQL.")

    if "python" not in skills:
        suggestions.append("Learn Python.")

    if "machine learning" not in skills:
        suggestions.append("Learn Machine Learning.")

    if "communication" not in skills:
        suggestions.append("Mention Communication Skill.")

    if len(suggestions) == 0:
        suggestions.append("Excellent Resume!")

    return missing, suggestions