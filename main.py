
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import re
from fastapi.middleware.cors import CORSMiddleware
from rag.search_evidence import search_evidence
from rag.generate_explanation import generate_explanation


app = FastAPI(title="Fake News Detection API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


model = joblib.load("models/fake_news_model.pkl")
vectorizer = joblib.load("models/tfidf_vectorizer.pkl")



class NewsRequest(BaseModel):
    text: str



def preprocess_text(text):
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"<.*?>", "", text)
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text



@app.post("/predict")
def predict_news(request: NewsRequest):

    cleaned_text = preprocess_text(request.text)

    news_vector = vectorizer.transform([cleaned_text])

    prediction = int(model.predict(news_vector)[0])
    probabilities = model.predict_proba(news_vector)[0]

    fake_probability = float(probabilities[0] * 100)
    real_probability = float(probabilities[1] * 100)

    confidence = float(max(probabilities) * 100)

    if prediction == 0:
        result = "Fake News"
    else:
        result = "Real News"

    return {
    "prediction": result,
    "fake_probability": round(fake_probability, 2),
    "real_probability": round(real_probability, 2),
    "confidence": round(confidence, 2),
    "disclaimer": "This is an ML model prediction, not factual verification."
    }
@app.post("/evidence")
def get_evidence(request: NewsRequest):

    results = search_evidence(request.text)

    return {
        "query": request.text,
        "evidence": results
    }
@app.post("/analyze")
def analyze_news(request: NewsRequest):

    cleaned_text = preprocess_text(request.text)
    news_vector = vectorizer.transform([cleaned_text])

    prediction = int(model.predict(news_vector)[0])
    probabilities = model.predict_proba(news_vector)[0]

    fake_probability = float(probabilities[0] * 100)
    real_probability = float(probabilities[1] * 100)
    confidence = float(max(probabilities) * 100)

    result = "Fake News" if prediction == 0 else "Real News"

    explanation_result = generate_explanation(request.text)

    return {
        "prediction": result,
        "confidence": round(confidence, 2),
        "fake_probability": round(fake_probability, 2),
        "real_probability": round(real_probability, 2),
        "explanation": explanation_result["explanation"],
        "evidence": explanation_result["evidence"],
        "disclaimer": "ML predictions are not factual verification. Evidence quality depends on the available sources."
    }