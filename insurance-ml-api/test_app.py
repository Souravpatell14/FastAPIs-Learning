import sys
from pathlib import Path
from fastapi.testclient import TestClient

APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from app import UserInput, app  # noqa: E402

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert "running" in response.json()["message"].lower()


def test_computed_fields():
    user = UserInput(
        age=58,
        weight=98.0,
        height=1.70,
        income_lpa=20.0,
        smoker=True,
        city="  mumbai  ",
        occupation="business_owner",
    )
    assert user.bmi == 33.91
    assert user.age_group == "middle_aged"
    assert user.lifestyle_risk == "high"
    assert user.city_tier == 1


def test_predict_low_category():
    payload = {
        "age": 22,
        "weight": 58.0,
        "height": 1.75,
        "income_lpa": 6.0,
        "smoker": False,
        "city": "Kanpur",
        "occupation": "student",
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 200
    assert response.json()["predicted_category"] == "Low"


def test_predict_high_category_case_insensitive_city():
    payload = {
        "age": 58,
        "weight": 98.0,
        "height": 1.70,
        "income_lpa": 20.0,
        "smoker": True,
        "city": "mumbai",
        "occupation": "business_owner",
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 200
    assert response.json()["predicted_category"] == "High"


def test_predict_invalid_age_returns_422():
    payload = {
        "age": 150,
        "weight": 70.0,
        "height": 1.70,
        "income_lpa": 10.0,
        "smoker": False,
        "city": "Delhi",
        "occupation": "student",
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 422


def test_predict_invalid_occupation_returns_422():
    payload = {
        "age": 30,
        "weight": 65.0,
        "height": 1.70,
        "income_lpa": 10.0,
        "smoker": False,
        "city": "Pune",
        "occupation": "astronaut",
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 422
