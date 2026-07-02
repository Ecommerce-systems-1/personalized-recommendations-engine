from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
from pathlib import Path

_state = {}

from app.data_generator import generate_synthetic_data
from app.recommender import Recommender


@asynccontextmanager
async def lifespan(app: FastAPI):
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


app = FastAPI(title="Recommendations Engine", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    rec = _state.get("rec")
    if rec is None:
        return {"ready": False, "matrix_shape": None}
    shape = list(rec.user_item_matrix.shape)
    return {"status": "ok", "ready": True, "matrix_shape": shape}


@app.get("/recommend")
def recommend(user_id: str, limit: int = Query(default=12, ge=1, le=50)):
    rec = _state["rec"]
    user_map = _state["user_map"]
    recs = rec.recommend(user_id, limit=limit)
    user_info = user_map.get(user_id)
    fallback = any(r.get("fallback") for r in recs)
    return {
        "user_id": user_id,
        "persona": user_info["persona"] if user_info else None,
        "limit": limit,
        "fallback": fallback,
        "recommendations": recs,
    }


@app.get("/users")
def list_users():
    counts = _state["purchase_counts"]
    users = _state["users"]
    return {"users": [{**u, "purchase_count": counts.get(u["user_id"], 0)} for u in users]}


@app.get("/products")
def list_products():
    return {"products": _state["products"]}


frontend_out = Path(__file__).parent.parent.parent / "frontend" / "out"
if frontend_out.exists():
    app.mount("/", StaticFiles(directory=str(frontend_out), html=True), name="static")