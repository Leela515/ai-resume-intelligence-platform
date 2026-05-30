from pydantic import BaseModel
from typing import List

class JobAnalysisRequest(BaseModel):
    resume_profile: str
    job_description: str

class SkillGap(BaseModel):
    skill: str
    category: str
    priority: str
    reason: str

class JobAnalysisResponse(BaseModel):
    match_score: int
    matched_skills: List[str]
    missing_skills: List[str]
    skill_gaps: List[SkillGap]
    ats_keywords: List[str]
    learning_roadmap: List[str]
    resume_improvement_suggestions: List[str]
    career_coach_analysis: str