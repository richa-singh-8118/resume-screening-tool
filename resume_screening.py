import spacy
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nlp = spacy.load("en_core_web_sm")

def preprocess(text):
    doc = nlp(text.lower())
    tokens = [
        token.lemma_ for token in doc
        if not token.is_stop and not token.is_punct
    ]
    return " ".join(tokens)

def match_resume(job_desc, resumes):
    processed_docs = [preprocess(job_desc)] + [preprocess(r) for r in resumes]
    vectorizer = TfidfVectorizer()
    tfidf = vectorizer.fit_transform(processed_docs)
    scores = cosine_similarity(tfidf[0:1], tfidf[1:]).flatten()
    return scores
