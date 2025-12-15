
from pydantic import BaseModel
from typing import List, Dict

class PredictionResponse(BaseModel):
    filename: str
    predicted_class: str
    confidence: float
    probabilities: Dict[str, float]
    probabilities: Dict[str, float]
    # For visualization
    original_signal: List[float] = None # First lead only for demo
    denoised_signal: List[float] = None # First lead only for demo
