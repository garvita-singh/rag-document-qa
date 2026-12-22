import os
from rag import add_document

def ingest_documents(folder_path="documents"):
    # Get all .txt files in the folder
    files = [f for f in os.listdir(folder_path) if f.endswith(".txt")]
    
    if not files:
        print("No .txt files found in documents folder!")
        return
    
    print(f"Found {len(files)} documents to ingest...")
    
    for filename in files:
        file_path = os.path.join(folder_path, filename)
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                text = f.read()
            add_document(text, doc_id=filename)
            print(f"✅ Successfully ingested: {filename}")
        except Exception as e:
            print(f"❌ Failed to ingest {filename}: {e}")
    
    print("Ingestion complete!")

if __name__ == "__main__":
    ingest_documents()