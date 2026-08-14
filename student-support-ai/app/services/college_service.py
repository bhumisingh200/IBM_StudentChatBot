import os
import json
from app.config import settings
from app.services.gemini_service import gemini_service

class CollegeService:
    def __init__(self):
        self.kb_path = os.path.join(settings.DOCUMENTS_DIR, "sample_college_kb.json")

    def _load_kb(self) -> str:
        if os.path.exists(self.kb_path):
            try:
                with open(self.kb_path, "r", encoding="utf-8") as f:
                    return f.read()
            except Exception as e:
                print(f"Error reading KB: {e}")
        return "No official college KB found."

    def answer_college_query(self, question: str) -> str:
        """Answers official administrative questions using strictly verified KB context."""
        kb_context = self._load_kb()
        
        system_instruction = f"""
You are EduMind College Student Support Officer.
Your primary rule:
CRITICAL HALLUCINATION PROTECTION:
You MUST answer questions strictly based on the Official College Knowledge Base provided below.
If the information requested is NOT present in the Official Knowledge Base, you MUST state clearly:
"I cannot verify this policy in the official college database. Please contact the administrative office directly at admin@edumind.edu."
Do NOT invent policies, dates, or contact details.

OFFICIAL COLLEGE KNOWLEDGE BASE:
{kb_context}
"""
        return gemini_service.generate_response(f"Student Administrative Question: {question}", system_instruction=system_instruction)

college_service = CollegeService()
