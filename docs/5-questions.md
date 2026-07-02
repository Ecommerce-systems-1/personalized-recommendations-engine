# 5-Questions

## What problem does this solve?
Generic "bestseller" product lists ignore individual purchase history. Showing users items they are likely to want based on behavioral similarity increases conversion rate and average order value.

## Who has this problem?
Mid-market ecommerce platforms (100K–10M users) that have accumulated purchase history and want to surface personalized discovery without investing in real-time ML infrastructure. Also ML engineers evaluating collaborative filtering approaches.

## What are we building?
A recommendations API backed by collaborative filtering: a user-item purchase matrix, cosine similarity computed at startup, and a `GET /recommend?user_id=X&limit=12` endpoint returning ranked products. Cold-start users fall back to popularity ranking. A Next.js demo lets visitors choose a synthetic shopper profile and watch their top-12 recommendations render instantly.

## Why this approach?
User-based collaborative filtering (cosine similarity on purchase vectors) is interpretable, requires no deep learning infrastructure, and works well for catalogs under 100K items. Pre-computing the similarity matrix at startup trades memory for sub-millisecond query latency.

## How do we know it works?
1. Unit tests assert that two users with identical purchase history get identical recommendations
2. Unit tests assert cold-start users receive popularity-ranked fallback (sorted by purchase count)
3. Unit test: user who bought product A but not B, where A-buyers also buy B → B appears in top 5 recommendations
4. API latency < 20ms at p99 (pre-computed matrix, no on-the-fly computation at request time)