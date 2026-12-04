
from fastapi import FastAPI, UploadFile, File, HTTPException
from pathlib import Path
import shutil
import tempfile

from app.services.resume_extractor import extract_resume_text

app = FastAPI(title="AI Resume Checker", version="1.0.0")


@app.get("/api/health")
def health():
    return {"status": "healthy", "service": "python-ai-service"}


@app.post("/api/resumes/extract")
async def extract_resume(file: UploadFile = File(...)):
    extension = Path(file.filename or "").suffix.lower()

    if extension not in [".pdf", ".docx"]:
        raise HTTPException(400, "Only PDF and DOCX files are supported")

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            suffix=extension, delete=False
        ) as temp_file:
            temp_path = temp_file.name
            shutil.copyfileobj(file.file, temp_file)

        text = extract_resume_text(temp_path)

        if not text.strip():
            raise HTTPException(422, "No readable text found in resume")

        return {
            "filename": file.filename,
            "character_count": len(text),
            "extracted_text": text
        }

    except HTTPException:
        raise
    except Exception:
        raise HTTPException(500, "Resume extraction failed")
    finally:
        if temp_path and Path(temp_path).exists():
            Path(temp_path).unlink()
        await file.close()

