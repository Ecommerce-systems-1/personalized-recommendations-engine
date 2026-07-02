from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_returns_ready():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["ready"] is True
    assert data["matrix_shape"] == [500, 200]


def test_recommend_returns_12_items():
    response = client.get("/recommend?user_id=user_001&limit=12")
    assert response.status_code == 200
    data = response.json()
    assert len(data["recommendations"]) == 12
    assert data["fallback"] is False


def test_recommend_cold_start():
    response = client.get("/recommend?user_id=nonexistent_user&limit=5")
    assert response.status_code == 200
    data = response.json()
    assert data["fallback"] is True
    assert len(data["recommendations"]) == 5


def test_recommend_limit_validation():
    response = client.get("/recommend?user_id=user_001&limit=100")
    assert response.status_code == 422


def test_users_endpoint():
    response = client.get("/users")
    assert response.status_code == 200
    assert len(response.json()["users"]) == 500