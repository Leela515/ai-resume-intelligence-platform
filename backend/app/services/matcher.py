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

    learning_roadmap = [
        f"Learn {skill} and build a small portfolio proof using it."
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
        "ats_keywords": jd_skills,
        "learning_roadmap": learning_roadmap,
        "summary": summary,
    }