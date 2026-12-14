# Production deployment

The FastAPI inference service is deployed on Vercel from the `main` branch.

- Health: `/health` (public)
- OpenAPI: `/docs`
- Single scoring: `POST /transactions/score` (requires `X-API-Key`)
- Batch scoring: `POST /transactions/batch-score` (requires `X-API-Key`)

## Authentication

The service uses a private, owner-managed API key. Configure the sensitive Vercel environment variable `API_KEY` for Production and Preview. Consumers send it in the `X-API-Key` request header. Do not commit, publish, log, or expose the key in URLs.

Scoring endpoints reject missing or invalid keys with HTTP 401 and fail closed with HTTP 503 if the server key is not configured. No external gateway credential is required.

## Input contract

The request contains `time`, `amount`, and exactly 28 finite numeric components, `V1` through `V28`. The service derives `Amount_log` and arranges the feature vector in the model's expected column order. Batch requests accept 1–100 transactions.

## Model limitations

The model is trained against anonymized PCA benchmark components V1–V28. This contract is not a general-purpose mapping for arbitrary payment records. The repository does not contain a validated transformation from ordinary payment fields to the benchmark components. Do not use its output as an automated financial decision without representative domain data, validated feature engineering, temporal testing, calibration, drift monitoring, and operational review.
