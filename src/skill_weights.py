SKILL_WEIGHTS = {
    "python": 10,
    "sql": 8,
    "machine learning": 10,
    "git": 4,
    "oop": 5,
    "dbms": 6,
    "data analysis": 7,
    "rest api": 5,
    "pandas": 6,
    "numpy": 6
}

def calculate_skill_score(matched_skills):
    score = 0

    for skill in matched_skills:
        score += SKILL_WEIGHTS.get(skill, 0)

    return score