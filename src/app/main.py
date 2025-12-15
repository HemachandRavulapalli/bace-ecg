
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api.endpoints import router
import os

app = FastAPI(
    title="ECG Arrhythmia Classification API",
    description="Backend for analyzing 6-lead ECGs using Deep Learning",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(router)

@app.get("/")
def read_root():
    return {"status": "online", "message": "ECG Analysis System Ready"}

# Create temp dir for uploads if not exists
os.makedirs("/tmp/ecg_uploads", exist_ok=True)
