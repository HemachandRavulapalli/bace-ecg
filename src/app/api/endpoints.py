
from fastapi import APIRouter, UploadFile, File, HTTPException
import shutil
import os
import uuid
from .endpoints import * 
# Actually just standard imports
from ..schemas import PredictionResponse
from ..services import inference_service

router = APIRouter()

@router.post("/predict", response_model=PredictionResponse)
async def predict_ecg(file: UploadFile = File(...)):
    # Validate extension
    allowed = {".pdf", ".png", ".jpg", ".jpeg"}
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in allowed:
        raise HTTPException(status_code=400, detail="Invalid file type. Supported: PDF, PNG, JPG")
    
    # Save temp
    temp_filename = f"{uuid.uuid4()}{ext}"
    temp_dir = "/tmp/ecg_uploads"
    os.makedirs(temp_dir, exist_ok=True)
    temp_path = os.path.join(temp_dir, temp_filename)
    
    try:
        with open(temp_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
            
        # Process
        result = inference_service.process_file(temp_path)
        return {
            "filename": file.filename,
            "predicted_class": result["predicted_class"],
            "confidence": result["confidence"],
            "probabilities": result["probabilities"],
            "original_signal": result["original_signal"],
            "denoised_signal": result["denoised_signal"]
        }
        
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Processing failed: {str(e)}")
        
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)
