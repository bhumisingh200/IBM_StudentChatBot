import re
from typing import Dict, Any

class ClassifierService:
    def classify_intent(self, text: str) -> Dict[str, Any]:
        """
        Classifies user prompt into intent categories:
        - STUDY: General academic questions, concepts, theory
        - CODING: Syntax errors, debug code, programming, nullpointer
        - COLLEGE: Certificates, fee, hostel, bonafide, scholarships, administrative
        - DOCUMENT: According to notes, uploaded pdf, page X
        - QUIZ: Generate quiz, test me, mcqs
        - SUMMARY: Summarize, key points, exam notes
        - COMPLAINT: Fan broken, wifi slow, fee issue ticket
        """
        lower = text.lower()
        
        # Check coding pattern
        if any(k in lower for k in ["code", "java", "python", "cpp", "c++", "nullpointer", "error", "bug", "exception", "public class", "def ", "function"]):
            return {"intent": "CODING", "confidence": 0.95, "description": "Programming & Code Analysis"}

        # Check document/RAG pattern
        if any(k in lower for k in ["pdf", "notes", "chapter", "document", "according to my", "page"]):
            return {"intent": "DOCUMENT", "confidence": 0.92, "description": "Document & Notes Q&A (RAG)"}
            
        # Check quiz pattern
        if any(k in lower for k in ["quiz", "test me", "mcq", "questions on", "practice questions"]):
            return {"intent": "QUIZ", "confidence": 0.95, "description": "Quiz & Question Generator"}

        # Check summary pattern
        if any(k in lower for k in ["summarize", "summary", "bullet points", "key concepts", "exam tips"]):
            return {"intent": "SUMMARY", "confidence": 0.90, "description": "AI Text & Chapter Summarizer"}

        # Check college services pattern
        if any(k in lower for k in ["bonafide", "certificate", "hostel", "bus", "transport", "scholarship", "fee payment", "college hours", "principal"]):
            return {"intent": "COLLEGE", "confidence": 0.94, "description": "Official College Knowledge Base Q&A"}

        # Check complaint ticket pattern
        if any(k in lower for k in ["complaint", "not working", "broken", "issue", "ticket", "repair", "complain"]):
            return {"intent": "COMPLAINT", "confidence": 0.93, "description": "Support Ticket & Service Request"}

        # Default fallback
        return {"intent": "STUDY", "confidence": 0.88, "description": "General Academic Study Tutor"}

classifier_service = ClassifierService()
