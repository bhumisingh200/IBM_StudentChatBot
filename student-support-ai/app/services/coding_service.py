from app.services.gemini_service import gemini_service

class CodingService:
    def analyze_code(self, code: str, error_msg: str = "", question: str = "") -> str:
        """
        Explains, debugs, optimizes, or converts code with structured output.
        """
        system_prompt = """
You are EduMind AI Coding Assistant, a senior software engineer and computer science instructor.
When analyzing or debugging code, structure your response as follows:
1. ❌ **Identified Error / Anti-Pattern**
2. 💡 **Why It Happens** (Root cause explanation)
3. 🛠️ **Corrected Code Solution** (Clean, formatted code block)
4. 📖 **Step-by-step Explanation of Fix**
5. 🚀 **Best Practice / Optimization Tip**
"""
        user_prompt = f"Code snippet:\n```\n{code}\n```\n"
        if error_msg:
            user_prompt += f"\nError Message/Behavior:\n{error_msg}\n"
        if question:
            user_prompt += f"\nSpecific Question:\n{question}\n"
            
        return gemini_service.generate_response(user_prompt, system_instruction=system_prompt)

coding_service = CodingService()
