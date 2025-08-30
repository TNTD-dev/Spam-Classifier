from src.model import build_model

def train_model(X_train, y_train):
    model, vectorizer = build_model()
    X_train_vec = vectorizer.fit_transform(X_train)
    model.fit(X_train_vec, y_train)
    return model, vectorizer
