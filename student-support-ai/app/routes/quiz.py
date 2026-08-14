from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any, Optional
from app.services.quiz_service import quiz_service

router = APIRouter(prefix="/api/ai/quiz", tags=["Quiz Generator"])

class QuizGenerateRequest(BaseModel):
    topic: str
    count: Optional[int] = 5
    difficulty: Optional[str] = "Medium"

class QuizEvaluateRequest(BaseModel):
    quiz: Dict[str, Any]
    user_answers: Dict[str, int]

@router.post("/generate")
def generate_quiz(req: QuizGenerateRequest):
    return quiz_service.generate_quiz(req.topic, req.count, req.difficulty)

@router.post("/evaluate")
def evaluate_quiz(req: QuizEvaluateRequest):
    return quiz_service.evaluate_quiz(req.quiz, req.user_answers)
