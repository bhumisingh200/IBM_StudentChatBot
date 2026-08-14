import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "8000"))
    DOCUMENTS_DIR: str = os.path.join(os.path.dirname(os.path.dirname(__file__)), "documents")
    
    # AI Model choice
    MODEL_NAME: str = "gemini-1.5-flash"

settings = Settings()

os.makedirs(settings.DOCUMENTS_DIR, exist_ok=True)
