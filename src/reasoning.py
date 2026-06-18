def generate_summary(matched_skills):

    if len(matched_skills) >= 5:
        return "Strong match for the role."

    elif len(matched_skills) >= 3:
        return "Moderate match for the role."

    elif len(matched_skills) >= 1:
        return "Partial match for the role."

    return "Not suitable for the role."