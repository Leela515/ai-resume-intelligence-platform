import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "gemma3:4b"

def generate_career_coach_analysis(
        resume_profile: str,
        job_description: str,
        structured_analysis: dict
) -> str:
    prompt = f"""
You are an expert AI/ML career coach and technical hiring advisor.

Your job is to analyze a candidate's resume against a job description and help them improve their chances of getting shortlisted.

You must:
- Evaluate how well the resume matches the role.
- Explain the strongest matching skills.
- Explain the missing skills and why they matter.
- Suggest role-specific project ideas based on the missing skills.
- If the role is AI/ML Engineer, Data Scientist, Applied AI Engineer, or MLOps-related, the project ideas MUST be AI/ML-focused.
- Connect missing technologies like CI/CD, Kubernetes to AI/ML systems.
- Recommend what candidate should learn first.
- Give practical portfolio-focused advice.
- Do not invent fake experience.
- Be realistic but encouraging.

Canidate Resume:
{resume_profile}

Job Description:
{job_description}

Structured Analysis:
{structured_analysis}

Write a detailed career coach analysis covering:

1. Overall profile assessment
2. Strongest matching skills
3. Important missing skills
4. Why the missing skills matter for this role
5. 2-3 strong portfolio project ideas tailored for this role
6. A prioritised roadmap to improve shortlisting chances
7. Suggestions to improve the resume for ATS and recruiter screening

Return only the final analysis text.
Do not use headings like "Here is".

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