
import json
import faiss
from pathlib import Path
from sentence_transformers import SentenceTransformer

# Get current folder
BASE_DIR = Path(__file__).resolve().parent

# Load evidence documents
with open(BASE_DIR / "evidence.json", "r", encoding="utf-8") as file:
    evidence = json.load(file)

# Load embedding model
print("Loading embedding model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load saved FAISS index
index = faiss.read_index(str(BASE_DIR / "evidence.index"))


def search_evidence(query, top_k=3):

    # Convert user query into embedding
    query_embedding = model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    query_embedding = query_embedding.astype("float32")

    # Search for similar evidence
    scores, indices = index.search(query_embedding, min(top_k, len(evidence)))

    results = []

    # Get matching documents
    for score, idx in zip(scores[0], indices[0]):

        if idx == -1:
            continue

        results.append({
            "text": evidence[idx]["text"],
            "source": evidence[idx]["source"],
            "source_url": evidence[idx]["source_url"],
            "published_at": evidence[idx]["published_at"],
            "stance": evidence[idx]["stance"],
            "similarity_score": round(float(score), 4)
        })

    return results


# Test the retrieval system
if __name__ == "__main__":

    query = input("Enter a news statement: ")

    results = search_evidence(query)

    print("\nRelevant Evidence:\n")

    for i, item in enumerate(results, start=1):

        print(f"Result {i}")
        print("Text:", item["text"])
        print("Source:", item["source"])
        print("Stance:", item["stance"])
        print("Similarity:", item["similarity_score"])
        print("-" * 50)
