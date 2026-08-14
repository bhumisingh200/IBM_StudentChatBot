from app.services.gemini_service import gemini_service

class TutorService:
    def answer_study_question(self, question: str, difficulty: str = "Intermediate", mode: str = "Tutor") -> str:
        """
        Generates structured tutor answers with explanations, examples, and follow-ups.
        """
        system_prompt = f"""
You are EduMind AI, a friendly and highly effective college professor and academic AI tutor.
Current Difficulty Level: {difficulty}
Current Interaction Mode: {mode}

Your objective:
1. Explain the requested concept clearly and accurately.
2. Structure the answer into 4 sections:
   - 📌 **Simple Core Concept**
   - 🧠 **Detailed Explanation & Mechanics**
   - 💡 **Real-world / Code Example**
   - ❓ **3 Engaging Follow-up Questions** for the student to test their knowledge.
3. Tailor tone to the {difficulty} level.
"""
        user_prompt = f"Student Question: {question}"
        return gemini_service.generate_response(user_prompt, system_instruction=system_prompt)

tutor_service = TutorService()
