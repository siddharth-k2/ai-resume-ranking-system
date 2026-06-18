from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def rank_resumes(job_desc, resumes):

    docs = [job_desc] + list(resumes.values())

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(docs)

    job_vector = vectors[0]

    resume_vectors = vectors[1:]

    scores = cosine_similarity(
        job_vector,
        resume_vectors
    )[0]

    results = []

    for name, score in zip(
        resumes.keys(),
        scores
    ):
        results.append((name, score))

    results.sort(
        key=lambda x: x[1],
        reverse=True
    )

    return results