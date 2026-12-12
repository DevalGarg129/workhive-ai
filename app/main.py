import logging
import time
from fastapi import FastAPI, HTTPException, Request

from app.schemas import (
    WorkerRequest,
    RecommendationResponse
)

from app.recommender import get_recommendations


app = FastAPI(
    title="WorkHive AI",
    description="AI-powered Worker Job Recommendation System",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to WorkHive AI",
        "status": "Running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

@app.post(
    "/predict",
    response_model=RecommendationResponse
)

def predict(request: WorkerRequest):
    try:
        recommendations = get_recommendations(
            skills=request.skills,
            experience=request.experience,
            preferred_category=request.preferred_category,
            top_n=request.top_n
        )

        return {
            "recommendations": recommendations
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Recommendation failed."
        ) from error


# Configure application logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

logger = logging.getLogger("workhive-ai")


@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.perf_counter()

    try:
        response = await call_next(request)

        duration = (time.perf_counter() - start_time) * 1000

        logger.info(
            "%s %s | Status: %s | Duration: %.2f ms",
            request.method,
            request.url.path,
            response.status_code,
            duration
        )

        return response

    except Exception:
        logger.exception(
            "Request failed: %s %s",
            request.method,
            request.url.path
        )
        raise