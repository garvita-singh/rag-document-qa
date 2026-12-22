from google import genai
import chromadb
import os
from dotenv import load_dotenv

load_dotenv()

# Setup Gemini
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is not configured")
client = genai.Client(api_key=GEMINI_API_KEY)

# Setup Chroma — uses built-in local embedding model automatically
chroma_client = chromadb.Client()
collection = chroma_client.get_or_create_collection(name="documents")

# Chunking
def chunk_text(text, chunk_size=500, overlap=50):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start = end - overlap
    return chunks

# Store chunks — Chroma embeds automatically
def add_document(text, doc_id):
    chunks = chunk_text(text)
    for i, chunk in enumerate(chunks):
        collection.add(
            ids=[f"{doc_id}_chunk_{i}"],
            documents=[chunk]
        )
    print(f"Added {len(chunks)} chunks from document: {doc_id}")

# Retrieve chunks — Chroma embeds query automatically
def retrieve_chunks(query, n_results=3):
    results = collection.query(
        query_texts=[query],
        n_results=n_results
    )
    return results["documents"][0]

# Generate answer using Gemini
def generate_answer(query):
    chunks = retrieve_chunks(query)
    context = "\n\n".join(chunks)
    prompt = f"""You are a helpful assistant. Answer the question using ONLY the context provided below.
If the answer is not in the context, say "I don't have enough information to answer this."

Context:
{context}

Question: {query}

Answer:"""
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt
    )
    return response.text
