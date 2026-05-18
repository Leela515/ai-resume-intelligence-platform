import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3"

def generate_llm_summary(
        resume_profile: str,
        job_description: str,
        structured_analysis: dict
) -> str:
    prompt = f"""
You are an AI career analysis assistant.

Use the structured analysis below to write a clear professional summary.
Do not invent skills that are not present.
Be specific and concise.

Resume Profile:
{resume_profile}

Job Description:
{job_description}

Structured Analysis:
{structured_analysis}

Write a 4-6 sentence summary explaining:
1. Overall match strength
2. Strongest aligned skills
3. Main missing skills
4. What the candidate should improve next
"""
    
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }   

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=60)
        response.raise_for_status()
        data = response.json()
        return data.get("response", "").strip()
    
    except requests.exceptions.RequestException as e:
        return f"LLM summary unavailable. Reason: {str(e)}"