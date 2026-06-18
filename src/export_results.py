import csv

def export_to_csv(results):

    with open(
        "ranking_results.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Rank",
            "Resume",
            "Similarity Score"
        ])

        for rank, (name, score) in enumerate(
                results,
                start=1):

            writer.writerow([
                rank,
                name,
                round(score * 100, 2)
            ])