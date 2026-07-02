# BRD

## Problem Statement
Without personalization, all users see identical product listings, leading to lower click-through rates and missed revenue. A lightweight collaborative filtering system can meaningfully personalize recommendations using existing purchase data without requiring real-time ML pipelines.

## High-Level Requirements

| ID | Requirement | Measure |
|----|-------------|---------|
| R01 | Personalized recommendations for known users | Top-N products ranked by collaborative score |
| R02 | Cold-start fallback | New users receive popularity-ranked products |
| R03 | API response time | p99 < 20ms |
| R04 | Similarity matrix built at startup | Server ready within 10s of start |
| R05 | Minimum recommendation diversity | Recommended products not already purchased by user |
| R06 | Configurable result count | `limit` param, default 12, max 50 |
| R07 | Demo supports 20+ synthetic personas | Dropdown lists all personas |

## Out of Scope
- Real-time model retraining on new purchases
- Content-based filtering (item features)
- A/B testing framework
- User authentication
- Real product catalog or images