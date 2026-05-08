from fastapi import FastAPI
from app.schemas.job_analysis import (
    JobAnalysisRequest,
    JobAnalysisResponse
)
from app.services.matcher import analyze_resume_against_job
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

    return JobAnalysisResponse(**result)