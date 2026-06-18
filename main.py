from src.load_data import read_file
from src.load_data import load_resumes
from src.ranker import rank_resumes
from src.skill_match import common_skills
from src.skill_weights import calculate_skill_score
from src.export_results import export_to_csv
from src.reasoning import generate_summary
from src.ats_score import get_missing_skills

job_desc = read_file("data/job_description.txt")

resumes = load_resumes("resumes")



ranking = rank_resumes(job_desc, resumes)


print("\n===== Resume Ranking =====\n")

for rank, (name, score) in enumerate(ranking, start=1):

    matched = common_skills(
        job_desc,
        resumes[name]
    )

    skill_score = calculate_skill_score(
        matched
    )

    summary = generate_summary(
        matched
    )

    missing = get_missing_skills(
        matched
    )

    print(f"\n{rank}. {name}")
    print(f"Similarity Score: {score:.2%}")
    print(f"Skill Score: {skill_score}")

    print(
        "Matched Skills:",
        ", ".join(matched)
    )

    print(
        "Missing Skills:",
        ", ".join(missing)
    )

    print(
        "Summary:",
        summary
    )

export_to_csv(ranking)

print("\nResults exported to ranking_results.csv")