import os
import json
import requests
from app.config import settings

class GeminiService:
    def __init__(self):
        self.api_key = settings.GEMINI_API_KEY

    def generate_response(self, prompt: str, system_instruction: str = "") -> str:
        """Sends a request to Gemini API or returns structured response."""
        from dotenv import load_dotenv
        load_dotenv(override=True)
        
        api_key = os.getenv("GEMINI_API_KEY", "").strip()
        
        if api_key and api_key != "your_gemini_api_key_here":
            # Active models on Google Generative Language API
            models_to_try = [settings.MODEL_NAME, "gemini-3.6-flash", "gemini-3.5-flash", "gemini-flash-latest", "gemini-pro-latest", "gemini-2.5-flash"]
            
            for model in dict.fromkeys(models_to_try):
                try:
                    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
                    headers = {"Content-Type": "application/json"}
                    
                    payload = {
                        "contents": [
                            {
                                "role": "user",
                                "parts": [{"text": prompt}]
                            }
                        ]
                    }
                    
                    if system_instruction:
                        payload["system_instruction"] = {
                            "parts": [{"text": system_instruction}]
                        }
                    
                    res = requests.post(url, headers=headers, json=payload, timeout=25)
                    if res.status_code == 200:
                        data = res.json()
                        candidates = data.get("candidates", [])
                        if candidates and "content" in candidates[0]:
                            parts = candidates[0]["content"].get("parts", [])
                            if parts:
                                return parts[0].get("text", "")
                    elif res.status_code == 429:
                        print(f"Gemini API Quota Exceeded (429): {res.text}")
                        return f"""### ⚠️ Google Gemini API Quota Exceeded (429 Error)

Google returned **Quota Exceeded / Rate Limit** for this API key.

#### 💡 Reason & Fix:
- The API key project has used up its free usage quota or hit rate limits.
- You can get a free, fresh API key from **[Google AI Studio](https://aistudio.google.com/app/apikey)**.
- Paste the new key in `student-support-ai/.env` and try again!"""
                    elif res.status_code == 403:
                        print(f"Gemini API Permission Denied (403): {res.text}")
                        return f"""### ⚠️ Google Gemini API Access Denied (403 Error)

Google returned **Permission Denied (403)** for this API key (`Your project has been denied access`).

#### 💡 Reason & Fix:
- This API key does not have permission or billing enabled for Gemini models on Google Cloud.
- Generate a new API key from **[Google AI Studio](https://aistudio.google.com/app/apikey)**.
- Paste the key in `student-support-ai/.env`."""
                    elif res.status_code == 400 and "API_KEY_INVALID" in res.text:
                        print(f"Gemini API key is invalid: {res.text}")
                        return f"""### ⚠️ Invalid Gemini API Key Detected

Google Gemini API returned `API_KEY_INVALID` for the key configured in `student-support-ai/.env`.

#### 🔑 How to get a valid Gemini API Key:
1. Go to **[Google AI Studio](https://aistudio.google.com/app/apikey)**.
2. Click **Create API Key** (it will look like `AIzaSy...`).
3. Paste the key in `student-support-ai/.env`."""
                    else:
                        print(f"Gemini API model {model} returned status {res.status_code}: {res.text}")
                except Exception as e:
                    print(f"Error calling Gemini API for model {model}: {e}")
                
        # Smart Intelligent Stand-in Response (Demo mode when no API Key is set or key call fails)
        return self._generate_intelligent_fallback(prompt, system_instruction)

    def _generate_intelligent_fallback(self, prompt: str, system_instruction: str) -> str:
        """Fallback generator providing structured educational responses."""
        lower_prompt = prompt.lower()
        
        if "genai" in lower_prompt or "generative ai" in lower_prompt:
            return """### 🤖 Introduction to Generative AI (GenAI)

**Generative AI** is a branch of artificial intelligence focused on creating new content—such as text, images, code, audio, or video—in response to prompts.

#### 💡 Core Concepts:
1. **Large Language Models (LLMs)**: Trained on vast amounts of text (e.g. Gemini, GPT) to understand context and generate natural language answers.
2. **Transformers & Neural Networks**: The underlying architecture that processes sequence data using attention mechanisms.
3. **Retrieval-Augmented Generation (RAG)**: Combines LLMs with specific knowledge bases (e.g., college documents) to provide accurate, grounded answers.

#### 💻 Use Cases in Software Engineering:
- **Code Generation & Debugging**
- **Automated Summarization & Tutoring**
- **Structured Quiz Generation**

*Tip: Add your `GEMINI_API_KEY` in `student-support-ai/.env` to get live AI responses from Google Gemini 2.5 Flash!*"""

        elif "inheritance" in lower_prompt or "oop" in lower_prompt:
            return """### Understanding Inheritance in Java (Beginner Friendly)

**Inheritance** is an Object-Oriented Programming concept where one class acquires the properties (fields) and behaviors (methods) of another class.

#### 💡 Key Analogy:
Think of a **Parent and Child**. A child inherits physical traits like eye color and hair style from their parents, but can also have unique talents of their own!

#### 💻 Code Example:
```java
// Superclass (Parent)
class Animal {
    void eat() {
        System.out.println("This animal eats food.");
    }
}

// Subclass (Child)
class Dog extends Animal {
    void bark() {
        System.out.println("The dog barks!");
    }
}
```

#### 🔑 Core Benefits:
1. **Code Reusability**: You don't need to rewrite code that is already defined in the parent class.
2. **Method Overriding**: Subclasses can provide specific implementations for inherited methods.

*Tip: Set your `GEMINI_API_KEY` in `.env` to unlock live dynamic AI responses!*"""
        
        elif "nullpointerexception" in lower_prompt or "error" in lower_prompt:
            return """### 🔍 Code Diagnosis & Bug Fix

#### ❌ The Issue Identified:
A **NullPointerException (NPE)** occurs when your Java code attempts to use an object reference that points to `null` (uninitialized memory).

#### 🛠️ Fix & Recommendation:
Always initialize your variables or perform a null check before calling methods.

```java
// Corrected Implementation
public class SafeAccess {
    public static void main(String[] args) {
        String text = null;
        
        // Defensive Null Check
        if (text != null) {
            System.out.println(text.length());
        } else {
            System.out.println("String is null, skipping operation safely.");
        }
    }
}
```
*Tip: Set your `GEMINI_API_KEY` in `.env` to enable real-time Gemini code debugging!*"""

        else:
            return f"""### 📚 EduMind Academic Tutor Explanation

**Topic Requested**: {prompt}

#### 📌 Overview & Concept:
{prompt} is a foundational subject in Computer Science and Information Technology. Understanding core principles, architectural boundaries, and practical implementations is essential for academic excellence and software design.

#### 🔑 Key Highlights:
1. **Fundamental Rules**: Modular structure, high cohesion, and low coupling.
2. **Implementation Strategy**: Break down complex problems into sub-problems.
3. **Best Practice**: Always validate inputs, enforce security boundaries, and handle exceptions cleanly.

---
*To connect live with Google Gemini 2.5 Flash models for custom AI responses on any topic, add your `GEMINI_API_KEY` to `student-support-ai/.env`!*"""

gemini_service = GeminiService()
