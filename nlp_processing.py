
import pandas as pd
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

df = pd.read_csv("dataset/preprocessed_news.csv")

df["processed_content"] = df["processed_content"].fillna("")

stop_words = set(stopwords.words("english"))
stop_words -= {"no", "nor", "not"}

def process_text(text):
    tokens = word_tokenize(str(text))
    tokens = [word for word in tokens if word not in stop_words]
    return tokens

df["tokens"] = df["processed_content"].apply(process_text)

print("Original text:")
print(df["processed_content"][0][:200])

print("\nTokenized text:")
print(df["tokens"][0][:200])

print("\nNLP processing completed!")

df.to_csv("dataset/nlp_processed_news.csv", index=False)
