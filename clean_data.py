
import pandas as pd
df = pd.read_csv("dataset/WELFake_Dataset.csv")

df = df.drop(columns=["Unnamed: 0"])
df["title"] = df["title"].fillna("")
df["text"] = df["text"].fillna("")

df["content"] = df["title"] + " " + df["text"]

df["content"] = df["content"].str.strip()

print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDataset shape:")
print(df.shape)

df.to_csv("dataset/cleaned_news.csv", index=False)

print("\nCleaned dataset saved successfully!")
