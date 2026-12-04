
import json
import requests

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL_NAME = "qwen3:4b"


def analyze_resume(resume_text: str, job_description: str = ""):

    prompt = f"""
You are a professional resume information extraction system.

Extract information from the resume.
Follow these rules:
1. Never invent candidate information.
2. Only include skills supported by resume evidence.
3. Do not confuse project experience with employment experience.
4. Use null for unavailable personal information.
5. Use empty arrays for missing sections.
6. Return valid JSON only.

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description if job_description else "Not provided"}

Return JSON in this structure:

{{
    "name": null,
    "email": null,
    "phone": null,
    "skills": [
        {{
            "name": "React.js",
            "category": "Frontend",
            "evidence": "Evidence from resume"
        }}
    ],
    "experience": [
        {{
            "job_title": null,
            "company": null,
            "duration": null,
            "description": null
        }}
    ],
    "education": [
        {{
            "degree": null,
            "institution": null,
            "year": null
        }}
    ],
    "projects": [
        {{
            "name": null,
            "technologies": [],
            "description": null
        }}
    ],
    "certifications": [],
    "summary": null
}}
"""

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": prompt,
                "format": "json",
                "stream": False,
                "think": False,
                "options": {
                    "temperature": 0,
                    "num_ctx": 4096
                }
            },
            timeout=300
        )

        response.raise_for_status()

        result = response.json()
        data = json.loads(result["response"])

        required_fields = [
            "name", "email", "phone", "skills",
            "experience", "education", "projects",
            "certifications", "summary"
        ]

        for field in required_fields:
            if field not in data:
                raise ValueError(f"Missing JSON field: {field}")

        return data

    except requests.RequestException as error:
        raise RuntimeError(f"Ollama connection failed: {error}")

    except (json.JSONDecodeError, ValueError) as error:
        raise RuntimeError(f"Invalid AI response: {error}")
