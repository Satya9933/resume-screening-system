
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

def rank_resumes(resumes, job_description):
    documents = [job_description] + resumes
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(documents)
    
    similarity_scores = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:])
    
    ranking = []
    for i, score in enumerate(similarity_scores[0]):
        ranking.append((i + 1, round(score * 100, 2)))

    df = pd.DataFrame(ranking, columns=["Resume No", "Match Percentage"])
    df = df.sort_values(by="Match Percentage", ascending=False)
    return df
