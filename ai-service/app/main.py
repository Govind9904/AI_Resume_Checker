
from fastapi import FastAPI

app = FastAPI(
    title="AI Resume Checker",
    description="Local AI resume analysis service",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "AI Resume Checker AI Service is running",
        "status": "success"
    }

@app.get("/api/health")
def health():
    return {
        "status": "healthy",
        "service": "python-ai-service"
    }
