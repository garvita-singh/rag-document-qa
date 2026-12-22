from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from rag import add_document, generate_answer

app = FastAPI()

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    # Read the file content
    content = await file.read()
    text = content.decode("utf-8")
    
    # Add to RAG pipeline
    add_document(text, doc_id=file.filename)
    
    return {"message": f"Document '{file.filename}' uploaded and indexed successfully!"}

class QuestionRequest(BaseModel):
    question: str

@app.post("/ask")
async def ask_question(request: QuestionRequest):
    answer = generate_answer(request.question)
    return {"question": request.question, "answer": answer}