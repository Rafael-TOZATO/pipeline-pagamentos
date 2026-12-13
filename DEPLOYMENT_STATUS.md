# Production deployment

The FastAPI service is deployed on Vercel from the `main` branch.

- Health: `/health` (public)
- OpenAPI: `/docs`
- Single transaction scoring: `POST /transactions/score` (requires `X-API-Key`)
- Batch scoring: `POST /transactions/batch-score` (requires `X-API-Key`)

## Authentication

The service uses a private, owner-managed API key. Configure the sensitive Vercel environment variable `API_KEY` for Production and Preview. Consumers must send it in the `X-API-Key` request header. Do not commit, publish, log, or expose the key in URLs.

Scoring endpoints reject missing or invalid keys with HTTP 401 and fail closed with HTTP 503 if the server key is not configured. No RapidAPI credential is required.

## Runtime configuration

- `API_KEY`: sensitive direct-consumer authentication key.
- `FRAUD_THRESHOLD=0.30`
- `MODEL_PATH=artifacts/fraud_model.joblib`

## Model limitations

The model is trained against the anonymized PCA benchmark schema (`V1` through `V28`). It is not validated for direct use with arbitrary real payment payloads. Do not use its output as an automated financial decision without domain validation, calibration, temporal testing, drift monitoring, and operational review.
