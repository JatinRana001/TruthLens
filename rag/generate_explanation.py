
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

from rag.search_evidence import search_evidence


BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR.parent / ".env")


api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")


client = genai.Client(api_key=api_key)


def generate_explanation(news_text):

   
    evidence = search_evidence(news_text)

    
    evidence_context = ""

    for item in evidence:
        evidence_context += f"""
        Evidence: {item['text']}
        Source: {item['source']}
        Stance: {item['stance']}
        Similarity: {item['similarity_score']}
        """

    
    prompt = f"""
    You are a news analysis assistant.

    Analyze the following news statement using only the
    evidence provided below.

    News statement:
    {news_text}

    Retrieved evidence:
    {evidence_context}

    Instructions:
    1. Explain what the retrieved evidence says.
    2. Identify whether it supports, contradicts, or is
       insufficient to assess the statement.
    3. Do not invent facts or sources.
    4. Do not treat semantic similarity as proof.
    5. If the evidence is insufficient, clearly say so.
    6. These are demonstration records, not verified
       real-world news sources.

    Provide a clear and simple explanation.
    """

    
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return {
        "explanation": response.text,
        "evidence": evidence
    }



if __name__ == "__main__":

    news = input("Enter a news statement: ")

    result = generate_explanation(news)

    print("\nGemini Explanation:\n")
    print(result["explanation"])

    print("\nRetrieved Evidence:\n")

    for item in result["evidence"]:
        print(item["text"])
        print("Source:", item["source"])
        print("-" * 40)
