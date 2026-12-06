# TruthLens – AI-Powered Fake News Detection System

TruthLens is an AI-powered fake news detection and news analysis application that combines Machine Learning, Natural Language Processing (NLP), Retrieval-Augmented Generation (RAG), and Google's Gemini API.

The application analyzes news text, predicts whether it is likely to be fake or real based on a trained ML model, retrieves relevant evidence from its evidence database, and generates an AI-powered explanation.

> **Disclaimer:** A machine learning prediction is not proof that a news article is true or false. The quality of the explanation depends on the available evidence sources.

## Features

- **Fake News Classification:** Uses Logistic Regression to classify news as Fake or Real.
- **Natural Language Processing:** Cleans and processes news text before classification.
- **TF-IDF Vectorization:** Converts text into numerical features.
- **Confidence Scores:** Displays fake and real class probability estimates.
- **RAG-Based Evidence Retrieval:** Uses Sentence Transformers and FAISS to retrieve semantically similar evidence.
- **AI-Powered Explanation:** Uses Google's Gemini API to generate explanations based on retrieved evidence.
- **Interactive Web Interface:** React-based frontend for submitting news and viewing analysis results.
- **REST API:** FastAPI backend connects the frontend with the ML and RAG components.

## Technologies Used

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | React.js, Vite |
| Backend | FastAPI |
| Machine Learning | Scikit-learn |
| NLP | NLTK |
| Feature Extraction | TF-IDF |
| ML Algorithm | Logistic Regression |
| Embeddings | Sentence Transformers |
| Vector Database | FAISS |
| Generative AI | Google Gemini API |
| Model Storage | Joblib |

## Project Architecture

1. User enters a news article or statement through the React frontend.
2. The frontend sends the input to the FastAPI backend.
3. The backend preprocesses the input.
4. The trained Logistic Regression model predicts Fake or Real.
5. The model calculates fake and real class probability estimates.
6. The RAG component retrieves relevant records from the evidence database using vector similarity.
7. Gemini generates an explanation using the retrieved evidence.
8. The backend returns the prediction, probabilities, explanation, and evidence to the frontend.

## Project Structure

```text
TruthLens/
│
├── dataset/
│   └── (Dataset CSV files - stored locally)
│
├── models/
│   ├── fake_news_model.pkl
│   └── tfidf_vectorizer.pkl
│
├── rag/
│   ├── evidence.json
│   ├── build_index.py
│   ├── search_evidence.py
│   ├── generate_explanation.py
│   └── evidence.index
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── notebook/
├── clean_data.py
├── download_nltk.py
├── explore_data.py
├── preprocess_data.py
├── nlp_processing.py
├── tfidf_vectorization.py
├── predict.py
├── main.py
├── requirements.txt
├── .env
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/JatinRana001/TruthLens.git
cd TruthLens
```

### 2. Create a Python virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never upload your `.env` file or share your API key publicly.

### 5. Prepare the dataset and trained models

The large dataset CSV files are not included in this GitHub repository.

Download the WELFake dataset and place the original file at:

```text
dataset/WELFake_Dataset.csv
```

If you are starting from scratch, run the data preparation and training scripts in their intended order to generate the processed dataset and model files.

The trained model and vectorizer are stored in the `models/` directory.

### 6. Build the RAG index

If the FAISS index is not included or needs to be regenerated, run:

```bash
python rag/build_index.py
```

### 7. Start the FastAPI backend

From the project root:

```bash
uvicorn main:app --reload
```

Backend API:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 8. Start the React frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend:

```text
http://localhost:5173
```

## API Endpoint

### POST `/analyze`

Analyzes submitted news text and returns the ML prediction, probability estimates, AI explanation, and retrieved evidence.

Example request:

```json
{
  "text": "The Earth revolves around the Sun."
}
```

The response includes:

- Prediction
- Model confidence
- Fake probability
- Real probability
- Gemini explanation
- Retrieved evidence
- Disclaimer

## Machine Learning Model

The current classifier uses Logistic Regression with TF-IDF features.

The model was trained using the WELFake dataset.

**Reported test accuracy: 95.76%**

This result is based on the project's current train/test evaluation. It does not guarantee the same performance on new, real-world news.

## Current Limitations

- The current evidence database contains demonstration records and is not yet a comprehensive real-world fact-checking database.
- Retrieved semantic similarity does not establish whether a claim is true.
- The classifier may perform differently on recent, unfamiliar, or short news statements.
- Gemini explanations depend on the quality and relevance of retrieved evidence.
- The model's confidence is a class probability estimate, not a verified probability that the claim is true.

## Future Enhancements

- Integrate real-time news and fact-checking sources.
- Expand the evidence database with reliable, dated sources and source links.
- Improve evidence relevance filtering and retrieval.
- Add multilingual fake news detection.
- Add user analysis history.
- Deploy the application online.
- Improve model performance through additional evaluation and experimentation.

## Author

**Jatin Rana**

Machine Learning and Artificial Intelligence Project

GitHub: https://github.com/JatinRana001

---

**TruthLens – Analyze News. Explore Evidence. Think Critically.**