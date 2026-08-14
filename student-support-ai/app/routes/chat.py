from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.tutor_service import tutor_service
from app.services.gemini_service import gemini_service

router = APIRouter(prefix="/api/ai", tags=["Study & Tutor"])

class ChatRequest(BaseModel):
    message: str
    difficulty: Optional[str] = "Intermediate"
    mode: Optional[str] = "Tutor"  # Tutor, Doubt, Summarize

@router.post("/chat")
def chat_with_tutor(req: ChatRequest):
    if req.mode == "Summarize":
        prompt = f"Summarize the following text or topic into key concepts, bullet points, and exam tips:\n{req.message}"
        response = gemini_service.generate_response(prompt)
    else:
        response = tutor_service.answer_study_question(req.message, req.difficulty, req.mode)
        
    return {
        "reply": response,
        "difficulty": req.difficulty,
        "mode": req.mode
    }
