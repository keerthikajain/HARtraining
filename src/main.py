"""
main.py – HAR Router FastAPI backend
Exposes a /predict endpoint that accepts 561 sensor feature values
and returns the predicted activity, cluster ID, and class probabilities.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List

from src.predict import predict_activity

# ── App setup ─────────────────────────────────────────────────────────────────
app = FastAPI(
    title="HAR Router API",
    description="Activity Recognition and Intelligent Routing System",
    version="1.0.0",
)


# ── Request / Response schemas ────────────────────────────────────────────────
class PredictRequest(BaseModel):
    features: List[float] = Field(
        ...,
        min_length=561,
        max_length=561,
        description="List of exactly 561 sensor feature values",
    )


class PredictResponse(BaseModel):
    predicted_activity: str
    cluster: int
    probabilities: dict


# ── Endpoints ─────────────────────────────────────────────────────────────────
@app.get("/")
def root():
    """Health check – confirms the API is running."""
    return {"status": "ok", "message": "HAR Router API is running."}


@app.post("/predict", response_model=PredictResponse)
def predict(request: PredictRequest):
    """
    Predict the activity for a single sensor reading.

    - Accepts a JSON body with a 'features' list of 561 float values.
    - Returns the predicted activity label, cluster ID, and class probabilities.
    """
    # Validate feature count (pydantic handles this, but explicit check is clearer)
    if len(request.features) != 561:
        raise HTTPException(
            status_code=422,
            detail=f"Expected 561 features, got {len(request.features)}.",
        )

    try:
        result = predict_activity(request.features)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

    return result
