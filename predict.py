
import pandas as pd
import joblib
import re

model = joblib.load("models/fake_news_model.pkl")
vectorizer = joblib.load("models/tfidf_vectorizer.pkl")

def preprocess_text(text):
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"<.*?>", "", text)
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

news = input("Enter a news article: ")

processed_news = preprocess_text(news)

news_vector = vectorizer.transform([processed_news])

prediction = model.predict(news_vector)

if prediction[0] == 0:
    print("\nPrediction: Fake News")
else:
    print("\nPrediction: Real News")

probabilities = model.predict_proba(news_vector)

confidence = max(probabilities[0]) * 100

print(f"Model confidence: {confidence:.2f}%")