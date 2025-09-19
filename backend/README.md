# Sentiment Analyzer Backend

This is the backend service for the AI-Powered Sentiment Analyzer application, built with FastAPI and PyTorch.

## Features

- RESTful API for sentiment analysis
- Integration with pre-trained BERT models
- Local file storage integration for data storage
- Report generation capabilities

## Tech Stack

- Python 3.8+
- FastAPI
- PyTorch
- Transformers (Hugging Face)

## API Endpoints

### Sentiment Analysis

- `POST /api/v1/sentiment/analyze` - Analyze sentiment of a single text
- `POST /api/v1/sentiment/batch` - Analyze sentiment of multiple texts

### Reports

- `GET /api/v1/reports` - Get sentiment analysis reports
- `POST /api/v1/reports/generate` - Generate a sentiment analysis report

### Local Storage

- `POST /api/v1/storage/upload-file` - Upload a file to local storage
- `POST /api/v1/storage/upload-data` - Upload JSON data to local storage
- `GET /api/v1/storage/list-files` - List files in local storage
- `GET /api/v1/storage/download/{filename}` - Download a file from local storage

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the application:
   ```bash
   uvicorn app.main:app --reload
   ```

3. Access the API documentation at `http://localhost:8000/docs`

## Environment Variables

- `STORAGE_TYPE` - Storage type (default: local)
- `LOCAL_STORAGE_PATH` - Local storage path (default: ./data)