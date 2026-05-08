from pydantic import BaseModel
from typing import List

class JobAnalysisRequest(BaseModel):
    resume_profile: str
    job_description: str

class JobAnalysisResponse(BaseModel):
    match_score: int
    matched_skills: List[str]
    missing_skills: List[str]
    ats_keywords: List[str]
    learning_roadmap: List[str]
    summary: str