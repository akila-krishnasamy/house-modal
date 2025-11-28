from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
import joblib

app = FastAPI()
try:
    model = joblib.load("house_model.pkl")
except Exception:
    # If model isn't available at import time, set to None and let endpoints return a clear error
    model = None

class Input(BaseModel):
    data: Optional[list] = [8.3252, 41.0, 6.98, 1.02, 322, 2.55, 37.88, -122.23]

@app.post("/predict")
def predict(input: Input = Input()):
    if model is None:
        return {"error": "model not loaded"}
    pred = model.predict([input.data])
    return {"prediction": float(pred[0])}


@app.get("/")
def read_root():
    return {"message": "House price predictor API"}


@app.get("/health")
def health_check():
    return {"model_loaded": model is not None}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=10000)