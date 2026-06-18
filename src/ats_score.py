SKILLS = [
    "python",
    "sql",
    "machine learning",
    "git",
    "oop",
    "dbms",
    "data analysis",
    "rest api"
]

def get_missing_skills(matched):
    return [
        skill
        for skill in SKILLS
        if skill not in matched
    ]