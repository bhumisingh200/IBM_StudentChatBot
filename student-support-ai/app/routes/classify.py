from fastapi import APIRouter
from pydantic import BaseModel
from app.services.classifier_service import classifier_service

router = APIRouter(prefix="/api/ai", tags=["Classifier"])

class ClassifyRequest(BaseModel):
    prompt: str

@router.post("/classify")
def classify_prompt(req: ClassifyRequest):
    return classifier_service.classify_intent(req.prompt)
