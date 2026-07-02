import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from scipy.sparse import csr_matrix
from typing import List, Dict, Any


class Recommender:
    def __init__(self):
        self.user_item_matrix = None
        self.user_similarity = None
        self.popularity_rank: List[str] = []
        self.user_index: Dict[str, int] = {}
        self.product_index: Dict[str, int] = {}
        self.index_to_product: Dict[int, str] = {}
        self.products: List[Dict] = []
        self.user_purchases: Dict[str, set] = {}
        self._ready = False

    def fit(self, users, products, purchases):
        self.products = products
        self.user_index = {u["user_id"]: i for i, u in enumerate(users)}
        self.product_index = {p["product_id"]: i for i, p in enumerate(products)}
        self.index_to_product = {i: p["product_id"] for i, p in enumerate(products)}

        rows, cols, data = [], [], []
        self.user_purchases = {u["user_id"]: set() for u in users}
        for p in purchases:
            if p["user_id"] in self.user_index and p["product_id"] in self.product_index:
                rows.append(self.user_index[p["user_id"]])
                cols.append(self.product_index[p["product_id"]])
                data.append(1)
                self.user_purchases[p["user_id"]].add(p["product_id"])

        n_users = len(users)
        n_products = len(products)
        self.user_item_matrix = csr_matrix((data, (rows, cols)), shape=(n_users, n_products))

        dense = self.user_item_matrix.toarray().astype(np.float32)
        self.user_similarity = cosine_similarity(dense)

        product_counts = np.array(self.user_item_matrix.sum(axis=0)).flatten()
        self.popularity_rank = [
            self.index_to_product[i]
            for i in np.argsort(product_counts)[::-1]
        ]
        self._ready = True

    def recommend(self, user_id: str, limit: int = 12) -> List[Dict[str, Any]]:
        product_map = {p["product_id"]: p for p in self.products}

        if user_id not in self.user_index:
            results = []
            for pid in self.popularity_rank[:limit]:
                p = product_map[pid]
                results.append({**p, "score": 1.0, "fallback": True})
            return results

        user_idx = self.user_index[user_id]
        already_bought = self.user_purchases.get(user_id, set())

        sim_scores = self.user_similarity[user_idx]
        top_user_indices = np.argsort(sim_scores)[::-1][1:51]

        product_scores: Dict[str, float] = {}
        for other_idx in top_user_indices:
            weight = float(sim_scores[other_idx])
            if weight <= 0:
                continue
            other_user_id = [u for u, i in self.user_index.items() if i == other_idx]
            if not other_user_id:
                continue
            other_purchases = self.user_purchases.get(other_user_id[0], set())
            for pid in other_purchases:
                if pid not in already_bought:
                    product_scores[pid] = product_scores.get(pid, 0) + weight

        sorted_products = sorted(product_scores.items(), key=lambda x: x[1], reverse=True)
        results = []
        for pid, score in sorted_products[:limit]:
            p = product_map[pid]
            results.append({**p, "score": round(score, 4), "fallback": False})

        if len(results) < limit:
            seen = {r["product_id"] for r in results} | already_bought
            for pid in self.popularity_rank:
                if pid not in seen and len(results) < limit:
                    p = product_map[pid]
                    results.append({**p, "score": 0.0, "fallback": True})

        return results

    @property
    def ready(self) -> bool:
        return self._ready