import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv(override=True)

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def analyze_resume(resume_text, job_description):
    prompt = f"""
    You are an expert ATS (Applicant Tracking System) and technical recruiter.
    Compare the following resume against the job description.

    Return ONLY a valid JSON object with these exact keys:
    - "match_score": integer from 0 to 100
    - "matching_skills": list of strings
    - "missing_skills": list of strings
    - "strengths": list of 2-3 short strings
    - "suggestions": list of 3-4 actionable improvement strings

    Resume:
    {resume_text}

    Job Description:
    {job_description}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json"
        )
    )

    return json.loads(response.text)
