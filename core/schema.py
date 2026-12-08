from pydantic import BaseModel, Field
from typing import List


class SkillCategoryScore(BaseModel):
    category: str
    candidate_score: float = Field(ge=0, le=100)
    market_benchmark: float = Field(ge=0, le=100)


class ResumeAnalysisResult(BaseModel):
    candidate_label: str
    target_role: str
    word_count: int
    overall_score: float = Field(ge=0, le=100)
    skill_match_score: float = Field(ge=0, le=100)
    semantic_score: float = Field(ge=0, le=100)
    ats_structure_score: float = Field(ge=0, le=100)
    matched_skills: List[str]
    missing_critical_skills: List[str]
    missing_bonus_skills: List[str]
    ats_flags: List[str]
    radar_breakdown: List[SkillCategoryScore]
    extracted_projects: List[str]
    semantic_mode: str


class InterviewQuestionSet(BaseModel):
    questions: List[str]


class InterviewEvaluation(BaseModel):
    question: str
    technical_accuracy: int = Field(ge=1, le=10)
    clarity_score: int = Field(ge=1, le=10)
    strengths: str
    improvement_tip: str
    ideal_answer_summary: str


class RoadmapWeek(BaseModel):
    week_label: str
    focus_skills: List[str]
    concrete_tasks: List[str]
    mini_deliverable: str


class UpskillingRoadmap(BaseModel):
    weeks: List[RoadmapWeek]