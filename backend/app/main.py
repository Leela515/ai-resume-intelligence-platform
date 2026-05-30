from fastapi import FastAPI
from app.schemas.job_analysis import (
    JobAnalysisRequest,
    JobAnalysisResponse
)
from app.services.matcher import analyze_resume_against_job
from app.services.llm_service import generate_career_coach_analysis

app = FastAPI(
    title="AI Resume Intelligence API",
    description="API for resume-job matching, skill gap analysis and learning roadmap generation.",
    version="0.1.0",
)

@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "message": "AI Resume Intelligence API is running."
    }

@app.post("/analyze-job", response_model=JobAnalysisResponse)
def analyze_job(data: JobAnalysisRequest):
    result = analyze_resume_against_job(
        resume_profile=data.resume_profile,
        job_description=data.job_description
    )

    # Generate career coach analysis
    career_analysis = generate_career_coach_analysis(
        resume_profile=data.resume_profile,
        job_description=data.job_description,
        structured_analysis=result
    )

    result["career_coach_analysis"] = career_analysis

    return JobAnalysisResponse(**result)