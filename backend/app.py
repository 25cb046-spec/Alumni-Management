
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from google import genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Gemini configuration
API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing in the .env file")

client = genai.Client(api_key=API_KEY)

# Create FastAPI application
app = FastAPI(title="AlumniOS AI Assistant")

# Allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5500",
        "http://127.0.0.1:5500",
        "http://localhost:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request format
class ChatRequest(BaseModel):
    message: str

# Home route
@app.get("/")
def home():
    return {
        "message": "AlumniOS AI Assistant Backend is running!"
    }

# AI Chat endpoint
@app.post("/api/assistant/chat")
def chat_with_assistant(request: ChatRequest):

    try:
        prompt = f"""
        You are AlumniOS AI Assistant.

        You help college alumni, students, faculty,
        and administrators with alumni-related questions.

        You can help with:
        - Alumni networking
        - Career guidance
        - Mentorship
        - Job opportunities
        - Alumni events
        - College community
        - Professional development

        Give clear, friendly and helpful answers.
        Do not invent college-specific information.

        User question: {request.message}
        """

        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        return {
            "reply": response.text
        }

    except Exception as e:
        return {
            "reply": "Sorry, something went wrong. Please try again.",
            "error": str(e)
        }


   

