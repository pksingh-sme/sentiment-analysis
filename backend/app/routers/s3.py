from fastapi import APIRouter, HTTPException, UploadFile, File
from app.services.local_storage import LocalStorageService
import logging
import json
import os

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/storage", tags=["storage"])

# Initialize the storage service
try:
    storage_path = os.getenv('LOCAL_STORAGE_PATH', './data')
    storage_service = LocalStorageService(storage_path)
except Exception as e:
    logger.error(f"Failed to initialize storage service: {str(e)}")
    storage_service = None

@router.post("/upload-file")
async def upload_file(file: UploadFile = File(...)):
    """
    Upload a file to local storage
    """
    if storage_service is None:
        raise HTTPException(status_code=500, detail="Storage service not initialized")
    
    try:
        # Read file content
        content = await file.read()
        
        # Save to local storage
        file_path = storage_service.save_file(
            content.decode('utf-8'), 
            file.filename
        )
        
        return {
            "message": "File uploaded successfully", 
            "filename": os.path.basename(file_path),
            "path": file_path
        }
    except Exception as e:
        logger.error(f"Error uploading file: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error uploading file: {str(e)}")

@router.post("/upload-data")
async def upload_data(data: dict):
    """
    Upload JSON data to local storage
    """
    if storage_service is None:
        raise HTTPException(status_code=500, detail="Storage service not initialized")
    
    try:
        # Save to local storage
        file_path = storage_service.save_json(data)
        
        return {
            "message": "Data uploaded successfully", 
            "filename": os.path.basename(file_path),
            "path": file_path
        }
    except Exception as e:
        logger.error(f"Error uploading data: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error uploading data: {str(e)}")

@router.get("/list-files")
async def list_files(extension: str = None):
    """
    List files in local storage
    """
    if storage_service is None:
        raise HTTPException(status_code=500, detail="Storage service not initialized")
    
    try:
        files = storage_service.list_files(extension)
        return {"files": files}
    except Exception as e:
        logger.error(f"Error listing files: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error listing files: {str(e)}")

@router.get("/download/{filename}")
async def download_file(filename: str):
    """
    Download a file from local storage
    """
    if storage_service is None:
        raise HTTPException(status_code=500, detail="Storage service not initialized")
    
    try:
        content = storage_service.read_file(filename)
        return {"filename": filename, "content": content}
    except Exception as e:
        logger.error(f"Error downloading file {filename}: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error downloading file: {str(e)}")