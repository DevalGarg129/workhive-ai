
from pydantic import BaseModel, Field
from typing import List, Optional


class WorkerRequest(BaseModel):

    skills: List[str] = Field(
        min_length=1,
        description="Worker's technical skills"
    )

    experience: float = Field(
        ge=0,
        le=50
    )

    preferred_category: Optional[str] = None

    top_n: int = Field(
        default=5,
        ge=1,
        le=10
    )


class JobRecommendation(BaseModel):

    job_title: str
    category: str
    match_score: float

    matched_skills: List[str]
    missing_skills: List[str]
    required_skills: List[str]

    median_experience: float

    median_salary_usd: Optional[float]

    average_demand_score: float

    available_countries: List[str]
    remote_options: List[str]


class RecommendationResponse(BaseModel):

    recommendations: List[JobRecommendation]
