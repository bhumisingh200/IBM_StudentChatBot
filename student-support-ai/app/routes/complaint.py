from fastapi import APIRouter
from pydantic import BaseModel
from app.services.complaint_service import complaint_service

router = APIRouter(prefix="/api/ai", tags=["Complaint Classifier"])

class ComplaintRequest(BaseModel):
    description: str

@router.post("/complaint/classify")
def classify_complaint_ticket(req: ComplaintRequest):
    return complaint_service.classify_complaint(req.description)
