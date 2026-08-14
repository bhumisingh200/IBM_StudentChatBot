from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.coding_service import coding_service

router = APIRouter(prefix="/api/ai", tags=["Coding Assistant"])

class CodeRequest(BaseModel):
    code: str
    error_message: Optional[str] = ""
    question: Optional[str] = ""

@router.post("/coding")
def analyze_code(req: CodeRequest):
    result = coding_service.analyze_code(req.code, req.error_message, req.question)
    return {"analysis": result}
