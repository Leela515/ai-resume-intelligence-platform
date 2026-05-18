import re
from typing import List


SKILL_KEYWORDS = [
    "python",
    "sql",
    "fastapi",
    "docker",
    "kubernetes",
    "mlflow",
    "airflow",
    "pytorch",
    "tensorflow",
    "scikit-learn",
    "rag",
    "llm",
    "langchain",
    "llamaindex",
    "faiss",
    "postgresql",
    "aws",
    "azure",
    "gcp",
    "ci/cd",
    "git",
    "api",
    "nlp",
    "computer vision",
    "data engineering",
    "spark",
    "pandas",
    "numpy",
    "model deployment",
    "monitoring",
    "cloud deployment"
]

SKILL_CATEGORIES = {
    "python": "Programming",
    "sql": "Data",
    "fastapi": "Backend",
    "docker": "DevOps",
    "kubernetes": "MLOps",
    "mlflow": "MLOps",
    "airflow": "Data Engineering",
    "pytorch": "Machine Learning",
    "tensorflow": "Machine Learning",
    "scikit-learn": "Machine Learning",
    "rag": "LLM/RAG",
    "llm": "LLM/RAG",
    "langchain": "LLM/RAG",
    "llamaindex": "LLM/RAG",
    "faiss": "Vector Search",
    "postgresql": "Database",
    "aws": "Cloud",
    "azure": "Cloud",
    "gcp": "Cloud",
    "ci/cd": "DevOps",
    "git": "DevOps",
    "api": "Backend",
    "nlp": "AI",
    "computer vision": "AI",
    "data engineering": "Data Engineering",
    "spark": "Big Data",
    "pandas": "Data",
    "numpy": "Data",
    "model deployment": "MLOps",
    "monitoring": "MLOps",
    "cloud deployment": "Cloud"
}

LEARNING_ACTIONS = {
    "ci/cd": "Add GitHub Actions to run tests automatically whenever you push code.",
    "cloud deployment": "Deploy the FastAPI resume analysis API to Azure, Render, or Railway and document the live endpoint.",
    "kubernetes": "Containerize the FastAPI service and deploy it with Kubernetes using a simple deployment and service YAML.",
    "mlflow": "Add MLflow experiment tracking to log match scores, skill extraction results, latency, and model versions.",
    "airflow": "Build a simple DAG that runs weekly job description analysis and saves results.",
    "docker": "Create a Dockerfile for the FastAPI backend and document how to run it locally.",
    "fastapi": "Build and document REST API endpoints with request and response schemas.",
    "postgresql": "Store job descriptions, resume versions, analysis results, and run logs in PostgreSQL.",
    "langchain": "Use LangChain to build the LLM reasoning layer for resume improvement suggestions.",
    "llamaindex": "Use LlamaIndex to index resume/project documents and retrieve evidence for recommendations.",
    "faiss": "Use FAISS to retrieve the most relevant project experience from your portfolio/resume.",
    "azure": "Deploy the backend or automation workflow to Azure and document the deployment steps.",
    "aws": "Deploy the backend using AWS services and document infrastructure decisions.",
    "monitoring": "Add basic logging, latency tracking, and failure alerts for the API.",
}

RESUME_SUGGESTIONS = {
    "ci/cd": "Mention CI/CD workflows or GitHub Actions in your project descriptions.",
    "cloud deployment": "Add deployment details such as Azure, AWS, Render, or Railway hosting experience.",
    "kubernetes": "Mention container orchestration or deployment scalability experience.",
    "mlflow": "Include experiment tracking, model versioning, or evaluation pipeline details.",
    "airflow": "Mention workflow orchestration or scheduled data pipelines.",
    "monitoring": "Add API monitoring, logging, or latency tracking metrics.",
    "postgresql": "Mention database schema design or persistent storage integration.",
    "docker": "Explicitly mention containerization and reproducible environments.",
    "langchain": "Describe LLM orchestration or retrieval pipeline implementation.",
    "llamaindex": "Mention document indexing and retrieval architecture.",
    "faiss": "Describe vector search or semantic retrieval implementation.",
}

def normalize_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9+/.\-# ]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_skills(text: str) -> List[str]:
    text = normalize_text(text)
    found_skills = []

    for skill in SKILL_KEYWORDS:
        if skill in text:
            found_skills.append(skill)

    return sorted(set(found_skills))


def calculate_match_score(resume_skills: List[str], jd_skills: List[str]) -> int:
    if not jd_skills:
        return 0

    matched = set(resume_skills).intersection(set(jd_skills))
    score = (len(matched) / len(jd_skills)) * 100

    return round(score)


def analyze_resume_against_job(resume_profile: str, job_description: str) -> dict:
    resume_skills = extract_skills(resume_profile)
    jd_skills = extract_skills(job_description)

    print("Resume Text:", normalize_text(resume_profile))
    print("JD Text:", normalize_text(job_description))
    print("Resume Skills:", resume_skills)
    print("JD Skills:", jd_skills)

    matched_skills = sorted(set(resume_skills).intersection(set(jd_skills)))
    missing_skills = sorted(set(jd_skills).difference(set(resume_skills)))
    match_score = calculate_match_score(resume_skills, jd_skills)

    skill_gaps = []

    for skill in missing_skills:

        category = SKILL_CATEGORIES.get(skill, "Other")

        if category in ["MLOps", "Cloud", "DevOps"]:
            priority = "High"
        elif category in ["Machine Learning", "LLM/RAG"]:
            priority = "Medium"
        else:
            priority = "Low"

        skill_gaps.append({
            "skill": skill,
            "category": category,
            "priority": priority,
            "reason": f"{skill} was detected in the job description but missing from the resume."
        })

    learning_roadmap = [
        LEARNING_ACTIONS.get(
            skill,
            f"Learn {skill} and build a small portfolio proof using it."
        )
        for skill in missing_skills
    ]
    resume_improvement_suggestions = [
        RESUME_SUGGESTIONS.get(
            skill,
            f"Add stronger evidence of {skill} in project descriptions."
        )
        for skill in missing_skills
    ]

    summary = (
        f"The resume matches {len(matched_skills)} out of "
        f"{len(jd_skills)} detected job-required skills."
    )

    return {
        "match_score": match_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "skill_gaps": skill_gaps,
        "ats_keywords": jd_skills,
        "learning_roadmap": learning_roadmap,
        "resume_improvement_suggestions": resume_improvement_suggestions,
        "summary": summary,
    }