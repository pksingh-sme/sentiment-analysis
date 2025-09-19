from fastapi import APIRouter, HTTPException
from app.models.sentiment import ReportRequest
from app.services.report_service import ReportService
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/reports", tags=["reports"])

# Initialize the report service
try:
    report_service = ReportService()
except Exception as e:
    logger.error(f"Failed to initialize report service: {str(e)}")
    report_service = None

@router.get("/")
async def get_reports():
    """
    Get sentiment analysis reports
    """
    if report_service is None:
        raise HTTPException(status_code=500, detail="Report service not initialized")
    
    try:
        reports = report_service.get_reports()
        return {"reports": reports}
    except Exception as e:
        logger.error(f"Error getting reports: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error getting reports: {str(e)}")

@router.post("/generate")
async def generate_report(request: ReportRequest):
    """
    Generate a sentiment analysis report
    """
    if report_service is None:
        raise HTTPException(status_code=500, detail="Report service not initialized")
    
    try:
        report = report_service.generate_report(
            start_date=request.start_date,
            end_date=request.end_date
        )
        return {"report": report}
    except Exception as e:
        logger.error(f"Error generating report: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error generating report: {str(e)}")