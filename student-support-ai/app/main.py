from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.routes import classify, chat, coding, quiz, rag, college, complaint

app = FastAPI(
    title="EduMind AI Service",
    description="Python Microservice powering Gemini AI, RAG Vector Search, Intent Routing, Quiz Generation, and Support Classification",
    version="1.0.0"
)

# Enable CORS for Spring Boot & Web Frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Routers
app.include_router(classify.router)
app.include_router(chat.router)
app.include_router(coding.router)
app.include_router(quiz.router)
app.include_router(rag.router)
app.include_router(college.router)
app.include_router(complaint.router)

@app.get("/")
def root():
    return {
        "service": "EduMind AI Python Service",
        "status": "Online",
        "gemini_connected": bool(settings.GEMINI_API_KEY and settings.GEMINI_API_KEY != "your_gemini_api_key_here")
    }

@app.get("/health")
def health():
    return {"status": "UP"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host=settings.HOST, port=settings.PORT, reload=True)
