from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class SentimentRequest(BaseModel):
    text: str

class SentimentResult(BaseModel):
    text: str
    sentiment: str  # positive, negative, neutral
    confidence: float
    timestamp: datetime

class SentimentResponse(BaseModel):
    result: SentimentResult

class BatchSentimentRequest(BaseModel):
    texts: List[str]

class BatchSentimentResponse(BaseModel):
    results: List[SentimentResult]

class ReportRequest(BaseModel):
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None