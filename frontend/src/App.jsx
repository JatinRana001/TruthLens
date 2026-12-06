
import { useState } from "react";
import {
  ShieldCheck,
  Search,
  Newspaper,
  Sparkles,
  LoaderCircle,
} from "lucide-react";
import "./App.css";
import ReactMarkdown from "react-markdown";

function App() {
  const [news, setNews] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleAnalyze() {
    if (!news.trim()) return;

    setLoading(true);
    setResult(null);
    setError("");

    try {
      const response = await fetch("http://127.0.0.1:8000/analyze", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          text: news,
        }),
      });

      if (!response.ok) {
        throw new Error("Failed to analyze news.");
      }

      const data = await response.json();
      setResult(data);
    } catch (err) {
      setError(
        "Unable to connect to the backend. Please check if the server is running."
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="app">
      <nav className="navbar">
        <div className="logo">
          <ShieldCheck size={28} />
          <span>TruthLens</span>
        </div>

        <div className="nav-links">
          <a href="#home">Home</a>
          <a href="#about">About</a>
        </div>
      </nav>

      <main className="hero" id="home">
        <div className="tag">
          <Sparkles size={16} />
          AI-Powered News Analysis
        </div>

        <h1>
          Don't just read news.
          <br />
          <span>Verify it.</span>
        </h1>

        <p className="description">
          Analyze news articles using Machine Learning and NLP.
          Get predictions and understand the signals behind them.
        </p>

        <div className="analyzer">
          <div className="input-heading">
            <Newspaper size={20} />
            <span>Enter your news article</span>
          </div>

          <textarea
            placeholder="Paste your news headline or article here..."
            value={news}
            onChange={(e) => setNews(e.target.value)}
          />

          <div className="input-footer">
            <span>{news.length} characters</span>

            <button
              onClick={handleAnalyze}
              disabled={!news.trim() || loading}
            >
              {loading ? (
                <LoaderCircle size={18} />
              ) : (
                <Search size={18} />
              )}
              {loading ? "Analyzing..." : "Analyze News"}
            </button>
          </div>
        </div>

        {error && <p className="error-message">{error}</p>}

        {result && (
          <div className="result-card">
            <h2>Analysis Result</h2>

            <h3
              className={
                result.prediction === "Fake News"
                  ? "fake-result"
                  : "real-result"
              }
            >
              {result.prediction}
            </h3>

            <p>Model Confidence: {result.confidence}%</p>

            <div className="probability-section">
              <div className="probability-item">
                <div className="probability-label">
                  <span>Fake Probability</span>
                  <span>{result.fake_probability}%</span>
                </div>

                <div className="progress-track">
                  <div
                    className="progress-fill fake-bar"
                    style={{
                      width: `${result.fake_probability}%`,
                    }}
                  />
                </div>
              </div>

              <div className="probability-item">
                <div className="probability-label">
                  <span>Real Probability</span>
                  <span>{result.real_probability}%</span>
                </div>

                <div className="progress-track">
                  <div
                    className="progress-fill real-bar"
                    style={{
                      width: `${result.real_probability}%`,
                    }}
                  />
                </div>
              </div>
            </div>

            <div className="explanation-section">
              <h3>AI Explanation</h3>
              <div className="markdown-content">
                <ReactMarkdown>{result.explanation}</ReactMarkdown>
              </div>
            </div>

            <div className="evidence-section">
              <h3>Retrieved Evidence</h3>

              {result.evidence.map((item, index) => (
                <div className="evidence-item" key={index}>
                  <h4>Evidence {index + 1}</h4>

                  <p>{item.text}</p>

                  <div className="evidence-details">
                    <span>Source: {item.source}</span>
                    <span>Stance: {item.stance}</span>
                    <span>Similarity: {item.similarity_score}</span>
                  </div>
                </div>
              ))}
            </div>

            <small>{result.disclaimer}</small>
          </div>
        )}

        <p className="disclaimer">
          <ShieldCheck size={15} />
          AI predictions are not a substitute for factual verification.
        </p>
      </main>

      <footer id="about">
        <p>TruthLens © 2026 | AI-Powered Fake News Detection</p>
      </footer>
    </div>
  );
}

export default App;

