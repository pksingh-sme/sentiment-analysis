from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import sentiment, reports, s3
import os

app = FastAPI(
    title="Sentiment Analyzer API",
    description="API for analyzing customer feedback sentiment using BERT model",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(sentiment.router, prefix="/api/v1")
app.include_router(reports.router, prefix="/api/v1")
app.include_router(s3.router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": "Sentiment Analyzer API is running!"}

@app.get("/api/v1/health")
async def health_check():
    return {"status": "healthy"}

# Create data directory if it doesn't exist
data_dir = os.getenv('LOCAL_STORAGE_PATH', './data')
os.makedirs(data_dir, exist_ok=True)