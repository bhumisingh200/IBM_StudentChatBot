# 🧠 EduMind AI — Intelligent Student Learning & Support Assistant

**EduMind AI** is a state-of-the-art hybrid microservices platform engineered to assist computer science and university students with academic doubt solving, code debugging, document Q&A (RAG), quiz generation, official college administrative services, and support ticket management.

Built with a **Java Spring Boot** core application backend, a **Python FastAPI** AI microservice powered by **Google Gemini API** & **RAG Vector Search**, and a **modern responsive web interface**.

---

## 📐 Recommended Architecture

```
                    👩‍🎓 STUDENT (Web Browser)
                               │
                      HTML5 / CSS3 / JavaScript
                               │
                   Java Spring Boot Backend
                     (JWT Auth, DB, Proxy)
                               │
               ┌───────────────┴───────────────┐
               ▼                               ▼
       MySQL / H2 Database             Python AI Microservice
     (Users, Tickets, History)               (FastAPI)
                                               │
                                ┌──────────────┴──────────────┐
                                ▼                             ▼
                           Gemini API                    RAG Engine
                        (Study & Code AI)             (PDF / Notes Vector DB)
                                └──────────────┬──────────────┘
                                               ▼
                                   Response to Spring Boot
                                               │
                                      Student Interface
```

---

## 🌟 Key Features & Modules

### 🤖 1. AI Study Doubt Solver & Tutor
- **Interactive Tutor Mode**: Explains complex computer science topics (DBMS 3NF, OS Process vs Thread, DSA) step-by-step.
- **Difficulty Tuning**: Switch between **Beginner**, **Intermediate**, and **Advanced** explanation levels.
- **Follow-up Questions**: Automatically suggests 3 engaging follow-up questions to test student comprehension.

### 💻 2. AI Coding Assistant & Debugger
- **Error Diagnosis**: Identifies root causes of Java `NullPointerException`, syntax errors, and runtime bugs.
- **Side-by-Side Code Fix**: Displays corrected code blocks alongside best practices and optimization tips.
- **Multi-Language Support**: Supports Java, Python, C++, HTML, and JavaScript.

### 📄 3. Document AI & RAG Engine (PDF Q&A)
- **Multi-Format Ingestion**: Supports `.pdf`, `.txt`, `.docx`, `.md`, and `.csv` files.
- **Direct PDF Attachment**: Attach PDFs directly inside the AI Tutor chat bar via the paperclip button (**📎**).
- **Paste Raw Notes Option**: Paste chapter text directly to create an instant RAG knowledge base.
- **Grounded Q&A**: Retrieves vector source chunks and generates answers strictly from your uploaded study material without hallucination.

### 🧪 4. AI Quiz & Test Generator
- **Custom Quizzes**: Generate MCQs on any subject with custom question counts (3, 5, 10) and difficulty levels.
- **Interactive Player**: Test yourself in real-time with an interactive MCQ test player.
- **Automated Scoring**: Instant score percentage, correct answer breakdown, and detailed explanations.

### 📌 5. AI Text & Chapter Summarizer
- **Exam Revision Notes**: Converts long articles or chapter text into bullet points, key concepts, and exam tips.

### 🏫 6. Official Student Services Knowledge Base
- **Zero-Hallucination Guardrail**: Answers administrative questions (bonafide certificates, hostel rules, scholarship criteria, fee deadlines) strictly from the verified college database.

### 🎫 7. Smart Support Ticket Filing
- **AI Auto-Classification**: Automatically detects category (*Hostel*, *Finance*, *IT Support*, *Academics*), subcategory (*Electrical*, *Plumbing*), and urgency priority (*High*, *Medium*, *Low*).
- **Ticket Tracking**: Persists support tickets in the Spring Boot database for administrative resolution.

### 🎯 8. Personal Learning Analytics & Roadmap
- **Topic Mastery Tracking**: Visual analytics tracking quiz scores, tutor interactions, and overall mastery percentage.
- **AI Study Roadmap**: Recommends personalized study paths based on weak subject areas.

---

## 🛠️ Technology Stack

| Layer | Technology |
| :--- | :--- |
| **Frontend** | Vanilla HTML5, CSS3 (Glassmorphic dark design system, Outfit & Plus Jakarta Sans typography), JavaScript (ES6 Modules, Fetch API) |
| **Main Backend** | Java 17+, Spring Boot 3.2, Spring Security, JWT Authentication, Spring Data JPA |
| **AI Microservice** | Python 3.12, FastAPI, Uvicorn, Google Gemini API (`google-genai`), PyPDF, Sparse TF-IDF & Cosine Similarity Vector Store |
| **Database** | MySQL / Embedded H2 Database |

---

## 📂 Project Directory Structure

```
IBM_StudentChatBot/
├── edumind-backend/            # Java Spring Boot Main Backend
│   ├── pom.xml                 # Maven dependencies
│   └── src/main/
│       ├── java/com/edumind/
│       │   ├── EdumindApplication.java
│       │   ├── config/          # SecurityConfig, CorsConfig
│       │   ├── controller/      # AuthController, QuizController, ComplaintController, AiProxyController
│       │   ├── model/           # User, QuizResult, ComplaintTicket, ChatHistory
│       │   ├── repository/      # Spring Data Repositories
│       │   ├── security/        # JwtTokenProvider, JwtAuthenticationFilter
│       │   └── service/         # AuthService, QuizService, ComplaintService, AiGatewayService
│       └── resources/
│           └── application.yml  # Application properties (Port 8081)
│
├── student-support-ai/         # Python FastAPI AI Microservice
│   ├── requirements.txt        # Python dependencies
│   ├── .env                    # Gemini API key & settings
│   ├── documents/              # Storage for uploaded PDFs & college KB
│   └── app/
│       ├── main.py             # FastAPI entrypoint (Port 8000)
│       ├── config.py           # Microservice configuration
│       ├── rag/                # Document loader, chunker, embeddings, retriever
│       ├── routes/             # chat, coding, quiz, rag, college, complaint, classify
│       └── services/           # gemini_service, tutor_service, coding_service, quiz_service, college_service, complaint_service
│
└── frontend/                   # Web Single-Page Application
    ├── index.html              # Core application HTML layout
    ├── css/
    │   ├── styles.css          # Dark-mode design system
    │   └── components.css      # Chat bubbles, quiz player, cards
    └── js/
        ├── app.js              # Router & initializer
        ├── config.js           # API endpoint configurations
        ├── api.js              # Fetch API client
        ├── auth.js             # JWT authentication manager
        └── modules/            # tutor.js, coding.js, document.js, quiz.js, summary.js, college.js, complaints.js, analytics.js
```

---

## ⚡ Quick Start Guide

### Prerequisites
- **Java JDK 17+** (OpenJDK 17/21/25)
- **Apache Maven 3.8+**
- **Python 3.10+**

---

### Step 1: Configure Gemini API Key

Open [`student-support-ai/.env`](file:///c:/Users/admin/Downloads/IBM_StudentChatBot/student-support-ai/.env) and insert your Google Gemini API key:
```env
GEMINI_API_KEY=AIzaSyYourActualKeyHere
PORT=8000
HOST=0.0.0.0
```
> *Get a free API key from [Google AI Studio](https://aistudio.google.com/app/apikey).*

---

### Step 2: Start Python AI Microservice (Port 8000)

```powershell
cd student-support-ai
.\venv\Scripts\python.exe -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

---

### Step 3: Start Java Spring Boot Backend (Port 8081)

```powershell
cd edumind-backend
mvn spring-boot:run
```

---

### Step 4: Open Frontend Application

Open [`frontend/index.html`](file:///c:/Users/admin/Downloads/IBM_StudentChatBot/frontend/index.html) in your browser!

---

## 📝 License

This project is open-source under the MIT License.
