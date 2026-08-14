import os
import uuid
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from pydantic import BaseModel
from app.config import settings
from app.rag.document_loader import extract_text_from_pdf
from app.rag.chunker import split_text_into_chunks
from app.rag.retriever import rag_retriever
from app.services.gemini_service import gemini_service

router = APIRouter(prefix="/api/ai/rag", tags=["Document AI & RAG"])

class RAGQueryRequest(BaseModel):
    document_id: str
    question: str

class RAGIndexTextRequest(BaseModel):
    title: str
    text: str

@router.post("/index-text")
def index_raw_text(req: RAGIndexTextRequest):
    if not req.text or not req.text.strip():
        raise HTTPException(status_code=400, detail="Text content cannot be empty.")
        
    doc_id = str(uuid.uuid4())[:8]
    chunks = split_text_into_chunks(req.text)
    rag_retriever.index_document(doc_id, chunks)
    
    return {
        "document_id": doc_id,
        "filename": req.title or "Pasted_Notes.txt",
        "chunk_count": len(chunks),
        "message": "Raw text successfully indexed into RAG Vector Store."
    }

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    filename_lower = file.filename.lower()
    allowed_exts = ('.pdf', '.txt', '.md', '.csv', '.doc', '.docx')
    
    if not any(filename_lower.endswith(ext) for ext in allowed_exts):
        raise HTTPException(
            status_code=400, 
            detail="Unsupported file format. Please upload a PDF (.pdf), Text (.txt), Markdown (.md), or Word document (.docx)."
        )
        
    doc_id = str(uuid.uuid4())[:8]
    save_path = os.path.join(settings.DOCUMENTS_DIR, f"{doc_id}_{file.filename}")
    
    with open(save_path, "wb") as f:
        content = await file.read()
        f.write(content)
        
    # Extract text
    if filename_lower.endswith('.pdf'):
        raw_text = extract_text_from_pdf(save_path)
    else:
        raw_text = content.decode("utf-8", errors="ignore")
        
    if not raw_text or not raw_text.strip():
        raise HTTPException(
            status_code=400,
            detail="Could not extract text from the document. If it is a scanned PDF image, please provide a text-searchable PDF."
        )

    # Chunking & Indexing into Vector Store
    chunks = split_text_into_chunks(raw_text)
    rag_retriever.index_document(doc_id, chunks)
    
    return {
        "document_id": doc_id,
        "filename": file.filename,
        "chunk_count": len(chunks),
        "message": "Document uploaded and indexed successfully into RAG Vector Store."
    }

@router.post("/query")
def query_document(req: RAGQueryRequest):
    relevant_chunks = rag_retriever.retrieve_relevant_chunks(req.document_id, req.question, top_k=3)
    
    if not relevant_chunks:
        return {
            "answer": "Document not found or no text indexed. Please upload a PDF first.",
            "sources": []
        }
        
    context_text = "\n\n".join([f"[Chunk {c['id']}]: {c['text']}" for c in relevant_chunks])
    
    system_prompt = f"""
You are EduMind Document Q&A Assistant.
Answer the user's question using ONLY the provided document context chunks below.
If the answer cannot be determined from the context, state clearly: "Based on the uploaded document, I could not find information regarding this question."

DOCUMENT CONTEXT:
{context_text}
"""
    answer = gemini_service.generate_response(f"Question on document: {req.question}", system_instruction=system_prompt)
    
    return {
        "answer": answer,
        "sources": [{"chunk_id": c["id"], "score": round(c["score"], 3)} for c in relevant_chunks]
    }
