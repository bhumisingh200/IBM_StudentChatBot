import json
from typing import List, Dict, Any
from app.services.gemini_service import gemini_service

class QuizService:
    def generate_quiz(self, topic: str, count: int = 5, difficulty: str = "Medium") -> Dict[str, Any]:
        """Generates a structured multiple choice quiz."""
        system_prompt = f"""
You are EduMind AI Quiz Generator.
Generate a JSON object containing {count} multiple-choice questions about '{topic}' at '{difficulty}' difficulty level.

Output MUST be valid JSON with exact structure:
{{
  "topic": "{topic}",
  "difficulty": "{difficulty}",
  "questions": [
    {{
      "id": 1,
      "question": "Question text here",
      "options": ["Option A", "Option B", "Option C", "Option D"],
      "correct_index": 0,
      "explanation": "Why this answer is correct."
    }}
  ]
}}
Do NOT output markdown ticks ````json` if possible, return raw JSON string.
"""
        raw_response = gemini_service.generate_response(f"Generate quiz on {topic}", system_instruction=system_prompt)
        
        # Parse JSON from response
        try:
            cleaned = raw_response.replace("```json", "").replace("```", "").strip()
            data = json.loads(cleaned)
            return data
        except Exception:
            # Fallback mock quiz structure for stability
            return self._build_fallback_quiz(topic, count, difficulty)

    def evaluate_quiz(self, quiz: Dict[str, Any], user_answers: Dict[str, int]) -> Dict[str, Any]:
        """Evaluates student submitted answers against correct options."""
        questions = quiz.get("questions", [])
        total = len(questions)
        correct_count = 0
        details = []

        for q in questions:
            q_id = str(q.get("id"))
            user_ans = user_answers.get(q_id, -1)
            correct_ans = q.get("correct_index", 0)
            is_correct = (user_ans == correct_ans)
            if is_correct:
                correct_count += 1
                
            details.append({
                "id": q.get("id"),
                "question": q.get("question"),
                "user_answer": user_ans,
                "correct_answer": correct_ans,
                "is_correct": is_correct,
                "explanation": q.get("explanation")
            })

        score_percent = round((correct_count / max(total, 1)) * 100, 1)
        return {
            "topic": quiz.get("topic", "General"),
            "total_questions": total,
            "correct_count": correct_count,
            "score_percentage": score_percent,
            "details": details
        }

    def _build_fallback_quiz(self, topic: str, count: int, difficulty: str) -> Dict[str, Any]:
        """Generates fallback quiz data."""
        return {
            "topic": topic,
            "difficulty": difficulty,
            "questions": [
                {
                    "id": 1,
                    "question": f"Which of the following is a primary characteristic of {topic}?",
                    "options": [
                        "Modular and reusable design",
                        "Single-threaded static execution",
                        "Deprecated system structure",
                        "Manual memory leak generation"
                    ],
                    "correct_index": 0,
                    "explanation": f"{topic} emphasizes modularity, abstraction, and clean architecture."
                },
                {
                    "id": 2,
                    "question": f"What is the recommended best practice when implementing {topic}?",
                    "options": [
                        "Ignoring exception handling",
                        "Encapsulation and clean boundaries",
                        "Hardcoding credentials",
                        "Bypassing data validation"
                    ],
                    "correct_index": 1,
                    "explanation": "Encapsulation ensures secure and maintainable software components."
                }
            ]
        }

quiz_service = QuizService()
