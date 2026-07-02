# Architecture

## System Diagram

```
┌───────────────────────────────────────────────────────────────┐
│                    Docker Container                            │
│                                                               │
│  ┌──────────┐    ┌──────────────────────────────────────┐    │
│  │ Next.js  │    │      FastAPI (Python)                 │    │
│  │  Static  │───▶│                                      │    │
│  │  :3000   │    │  /recommend   /users   /products     │    │
│  └──────────┘    │                                      │    │
│       │          │  ┌────────────────────────────────┐  │    │
│  nginx:7860      │  │  In-Memory State (startup)     │  │    │
│  proxies to      │  │  - user_item_matrix (sparse)    │  │    │
│  Next.js static  │  │  - user_similarity (dense)      │  │    │
│  + /api/* → :8000│  │  - popularity_rank (list)       │  │    │
│                  │  └────────────────────────────────┘  │    │
│                  └──────────────────────────────────────┘    │
└───────────────────────────────────────────────────────────────┘
```

## Startup Flow
1. FastAPI starts; generates 500 users, 200 products, ~15,000 purchase events
2. Builds sparse user-item matrix (500×200)
3. Computes cosine similarity → dense 500×500 ndarray
4. Computes popularity rank → sorted product list
5. All state stored in module-level AppState
6. FastAPI marks ready=True; health returns 200

## CAP Theorem
CA — single-node, no distribution. Consistency is guaranteed because the similarity matrix is immutable after startup. Availability is high since query logic is a pure matrix lookup.