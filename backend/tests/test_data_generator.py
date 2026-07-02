from app.data_generator import generate_synthetic_data, PERSONAS, PRODUCT_TEMPLATES


def test_generates_500_users():
    data = generate_synthetic_data(seed=42)
    assert len(data["users"]) == 500


def test_generates_200_products():
    data = generate_synthetic_data(seed=42)
    assert len(data["products"]) == 200


def test_generates_purchases():
    data = generate_synthetic_data(seed=42)
    assert len(data["purchases"]) > 0
    assert len(data["purchases"]) < 50000


def test_each_user_has_purchases():
    data = generate_synthetic_data(seed=42)
    user_ids = {u["user_id"] for u in data["users"]}
    purchasers = {p["user_id"] for p in data["purchases"]}
    assert purchasers == user_ids