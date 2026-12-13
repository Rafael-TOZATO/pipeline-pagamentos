# Production deployment

The FastAPI service is deployed on Vercel from the `main` branch.

- Health: `/health`
- OpenAPI: `/docs`
- Single transaction scoring: `POST /transactions/score`
- Batch scoring: `POST /transactions/batch-score`

Production environment variables:

- `REQUIRE_RAPIDAPI_SECRET=true`
- `FRAUD_THRESHOLD=0.30`
- `MODEL_PATH=artifacts/fraud_model.joblib`
- `RAPIDAPI_PROXY_SECRET`: configure as a sensitive secret after generating the gateway credential in RapidAPI.

Scoring endpoints remain unavailable until `RAPIDAPI_PROXY_SECRET` is configured. The health and documentation endpoints do not require gateway authentication.

The model is trained against the anonymized PCA benchmark schema (`V1` through `V28`). It is not validated for direct use with arbitrary real payment payloads.
