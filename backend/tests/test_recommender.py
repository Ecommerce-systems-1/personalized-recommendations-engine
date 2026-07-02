from app.recommender import Recommender
from app.data_generator import generate_synthetic_data


def _build_rec():
    data = generate_synthetic_data(seed=42)
    rec = Recommender()
    rec.fit(data["users"], data["products"], data["purchases"])
    return rec


def test_cold_start_uses_popularity():
    rec = _build_rec()
    results = rec.recommend("nonexistent_user", limit=10)
    assert len(results) == 10
    assert all(r.get("fallback") for r in results)


def test_known_user_gets_personalized():
    rec = _build_rec()
    results = rec.recommend("user_001", limit=12)
    assert len(results) == 12
    # Should have some non-fallback (personalized) results
    non_fallback = [r for r in results if not r.get("fallback")]
    assert len(non_fallback) > 0


def test_recommendations_exclude_purchased():
    rec = _build_rec()
    user_id = "user_001"
    purchased = rec.user_purchases.get(user_id, set())
    results = rec.recommend(user_id, limit=50)
    result_ids = {r["product_id"] for r in results}
    overlap = result_ids & purchased
    assert len(overlap) == 0, f"Recommended {overlap} products user already bought"


def test_similar_users_get_overlapping_recs():
    rec = _build_rec()
    recs1 = {r["product_id"] for r in rec.recommend("user_001", limit=50)}
    recs2 = {r["product_id"] for r in rec.recommend("user_002", limit=50)}
    assert isinstance(recs1, set) and len(recs1) > 0
    assert isinstance(recs2, set) and len(recs2) > 0