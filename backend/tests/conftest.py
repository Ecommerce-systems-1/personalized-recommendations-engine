import pytest
from fastapi.testclient import TestClient
from app.main import app, _state

@pytest.fixture(scope="session", autouse=True)
def setup_state():
    """Initialize the recommender state before any tests run."""
    from app.data_generator import generate_synthetic_data
    from app.recommender import Recommender
    data = generate_synthetic_data(seed=42)
    rec = Recommender()
    rec.fit(data["users"], data["products"], data["purchases"])
    _state["rec"] = rec
    _state["users"] = data["users"]
    _state["products"] = data["products"]
    _state["purchases"] = data["purchases"]
    _state["purchase_counts"] = {
        u["user_id"]: sum(1 for p in data["purchases"] if p["user_id"] == u["user_id"])
        for u in data["users"]
    }
    _state["user_map"] = {u["user_id"]: u for u in data["users"]}
    yield