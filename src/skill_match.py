SKILLS = [
    "python",
    "sql",
    "machine learning",
    "git",
    "oop",
    "dbms",
    "data analysis",
    "rest api",
    "flask",
    "pandas",
    "numpy",
    "scikit-learn"
]

def common_skills(job_desc, resume):

    job_desc = job_desc.lower()
    resume = resume.lower()

    matched = []

    for skill in SKILLS:

        if skill in job_desc and skill in resume:
            matched.append(skill)

    return matched