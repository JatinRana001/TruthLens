import pandas as pd
import re

df = pd.read_csv("dataset/cleaned_news.csv")

def preprocess_text(text):
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"<.*?>", "", text)
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

df["processed_content"] = df["content"].apply(preprocess_text)

print("Original text:")
print(df["content"][0][:300])

print("\nProcessed text:")
print(df["processed_content"][0][:300])

df.to_csv("dataset/preprocessed_news.csv", index=False)

print("\nPreprocessed dataset saved successfully!")