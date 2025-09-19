from fastapi import APIRouter, HTTPException
from app.models.sentiment import SentimentRequest, SentimentResponse, BatchSentimentRequest, BatchSentimentResponse
from app.services.sentiment_analyzer import SentimentAnalyzer
from app.services.report_service import ReportService
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/sentiment", tags=["sentiment"])

# Initialize the sentiment analyzer
try:
    analyzer = SentimentAnalyzer()
    report_service = ReportService()
except Exception as e:
    logger.error(f"Failed to initialize services: {str(e)}")
    analyzer = None
    report_service = None

@router.post("/analyze", response_model=SentimentResponse)
async def analyze_sentiment(request: SentimentRequest):
    """
    Analyze sentiment of a single text
    """
    if analyzer is None:
        raise HTTPException(status_code=500, detail="Sentiment analyzer not initialized")
    
    try:
        result = analyzer.analyze_sentiment(request.text)
        # Save result for reporting
        if report_service:
            report_service.save_analysis_result(result)
        return SentimentResponse(result=result)
    except Exception as e:
        logger.error(f"Error analyzing sentiment: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error analyzing sentiment: {str(e)}")

@router.post("/batch", response_model=BatchSentimentResponse)
async def analyze_batch_sentiment(request: BatchSentimentRequest):
    """
    Analyze sentiment of multiple texts
    """
    if analyzer is None:
        raise HTTPException(status_code=500, detail="Sentiment analyzer not initialized")
    
    try:
        results = analyzer.analyze_batch(request.texts)
        # Save results for reporting
        if report_service:
            for result in results:
                if 'error' not in result:
                    report_service.save_analysis_result(result)
        return BatchSentimentResponse(results=results)
    except Exception as e:
        logger.error(f"Error analyzing batch sentiment: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error analyzing batch sentiment: {str(e)}")