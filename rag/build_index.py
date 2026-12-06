
import json
import faiss
from pathlib import Path
from sentence_transformers import SentenceTransformer

# Get the current folder path
BASE_DIR = Path(__file__).resolve().parent

# Load evidence documents
with open(BASE_DIR / "evidence.json", "r", encoding="utf-8") as file:
    evidence = json.load(file)

# Extract text from evidence
documents = [item["text"] for item in evidence]

# Load embedding model
print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

# Convert documents into embeddings
print("Creating embeddings...")

embeddings = model.encode(
    documents,
    convert_to_numpy=True,
    normalize_embeddings=True
)

# Convert embeddings into float32
embeddings = embeddings.astype("float32")

# Create FAISS index
dimension = embeddings.shape[1]

index = faiss.IndexFlatIP(dimension)

# Add embeddings to index
index.add(embeddings)

# Save FAISS index
faiss.write_index(index, str(BASE_DIR / "evidence.index"))

print("\nEvidence indexing completed!")
print("Total documents:", index.ntotal)
print("Embedding dimensions:", dimension)
print("FAISS index saved successfully!")
