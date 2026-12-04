
from app.services.ollama_service import analyze_resume
import json

sample_resume = """
John Doe
Email: john@example.com

Skills:
React.js, Node.js, Express.js, MongoDB, MySQL.

Experience:
Software Developer at ABC Technologies.
Worked on REST APIs and React applications.

Projects:
Employee Management System using React and Node.js.

Education:
Bachelor of Computer Applications.
"""

try:
    result = analyze_resume(sample_resume)

    print("\nAI ANALYSIS RESULT:\n")
    print(json.dumps(result, indent=4))

except Exception as error:
    print("ERROR:", error)
