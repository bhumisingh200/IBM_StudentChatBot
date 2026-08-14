from fastapi import APIRouter
from pydantic import BaseModel
from app.services.college_service import college_service

router = APIRouter(prefix="/api/ai", tags=["College Services KB"])

class CollegeRequest(BaseModel):
    question: str

@router.post("/college/ask")
def ask_college_service(req: CollegeRequest):
    answer = college_service.answer_college_query(req.question)
    return {"answer": answer}
