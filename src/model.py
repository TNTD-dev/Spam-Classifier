from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import TfidfVectorizer

def build_model():
    """Khởi tạo model + vectorizer"""
    vectorizer = TfidfVectorizer(stop_words="english", max_features=5000)
    model = LogisticRegression(max_iter=1000)
    return model, vectorizer
