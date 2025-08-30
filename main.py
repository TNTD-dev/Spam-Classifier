from src.data_loader import fetch_spam_data
from src.preprocess import clean_text
from src.train import train_model
from src.evaluate import evaluate_model

from pathlib import Path
from sklearn.model_selection import train_test_split
import joblib

def load_dataset():
    ham_dir, spam_dir = fetch_spam_data()
    texts, labels = [], []

    for file in ham_dir.iterdir():
        with open(file, "r", encoding="latin-1") as f:
            texts.append(clean_text(f.read()))
            labels.append(0)  # 0 = ham

    for file in spam_dir.iterdir():
        with open(file, "r", encoding="latin-1") as f:
            texts.append(clean_text(f.read()))
            labels.append(1)  # 1 = spam

    return texts, labels

def main():
    # 1. Load data
    texts, labels = load_dataset()
    print(f"Tổng số email: {len(texts)}")

    # 2. Train/test split
    X_train, X_test, y_train, y_test = train_test_split(
        texts, labels, test_size=0.2, random_state=42
    )

    # 3. Train model
    model, vectorizer = train_model(X_train, y_train)

    # 4. Evaluate
    evaluate_model(model, vectorizer, X_test, y_test)

    # 5. Save model
    Path("models").mkdir(exist_ok=True)
    joblib.dump((model, vectorizer), "models/spam_classifier.pkl")
    print("✅ Model saved at models/spam_classifier.pkl")

if __name__ == "__main__":
    main()
