from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "Running"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_predict():
    payload = {
        "skills": [
            "Python",
            "Machine Learning",
            "SQL",
            "Pandas"
        ],
        "experience": 2,
        "preferred_category": "AI Engineering",
        "top_n": 3
    }

    response = client.post(
        "/predict",
        json=payload
    )

    assert response.status_code == 200

    data = response.json()

    assert "recommendations" in data
    assert len(data["recommendations"]) <= 3

    for job in data["recommendations"]:
        assert "job_title" in job
        assert 0 <= job["match_score"] <= 100

def test_invalid_experience():
    payload = {
        "skills": ["Python"],
        "experience": -2,
        "top_n": 3
    }

    response = client.post(
        "/predict",
        json=payload
    )

    assert response.status_code == 422
