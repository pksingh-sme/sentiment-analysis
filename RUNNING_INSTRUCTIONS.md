# Running the AI-Powered Sentiment Analyzer

This document provides instructions on how to run the complete application with all features working.

## Prerequisites

Before running the application, ensure you have the following installed:
- Python 3.8 or higher
- Node.js 14 or higher
- Docker (optional, but recommended)

## Option 1: Running with Docker (Recommended)

This is the easiest way to run the application as it handles all dependencies automatically.

1. Make sure Docker is installed and running on your system
2. From the project root directory, run:
   ```bash
   docker-compose up
   ```
3. Once the containers are running, access the application:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

## Option 2: Running Manually

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Start the backend server:
   ```bash
   uvicorn app.main:app --reload
   ```

### Frontend Setup

1. Open a new terminal and navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install Node.js dependencies:
   ```bash
   npm install
   ```

3. Start the frontend development server:
   ```bash
   npm start
   ```

## Accessing the Application

Once both servers are running:
- Open your browser and go to http://localhost:3000 to access the Sentiment Analyzer dashboard
- The backend API will be available at http://localhost:8000
- API documentation can be found at http://localhost:8000/docs

## Using the Application

1. **Sentiment Analysis Tab**:
   - Enter customer feedback in the text area
   - Click "Analyze Sentiment" to see the results
   - The analysis will show sentiment (positive/negative/neutral) and confidence score

2. **Reports Tab**:
   - View sentiment analysis reports and trends
   - See visualizations of sentiment distribution

## Troubleshooting

### Common Issues

1. **Port already in use**: If you see errors about ports being in use, you can modify the ports in `docker-compose.yml`

2. **Dependency installation errors**: 
   - For Python: Make sure you're using Python 3.8+
   - For Node.js: Make sure you're using Node.js 14+

3. **Frontend not connecting to backend**: 
   - Ensure the backend is running on port 8000
   - Check that the REACT_APP_API_URL in frontend/.env is correct

### Clearing Cache

If you experience issues, try clearing caches:

**For backend**:
```bash
# Deactivate and recreate virtual environment
deactivate
rm -rf venv
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**For frontend**:
```bash
# Remove node_modules and reinstall
rm -rf node_modules
npm install
```

## Data Storage

The application stores data locally in the `data/` directory. This includes:
- Uploaded files
- JSON data from sentiment analysis
- Reports

You can view the contents of this directory to see what data has been saved.

## API Endpoints

The backend provides several RESTful API endpoints:

### Sentiment Analysis
- POST `/api/v1/sentiment/analyze` - Analyze sentiment of a single text
- POST `/api/v1/sentiment/batch` - Analyze sentiment of multiple texts

### Reports
- GET `/api/v1/reports` - Get sentiment analysis reports
- POST `/api/v1/reports/generate` - Generate a sentiment analysis report

### Storage
- POST `/api/v1/storage/upload-file` - Upload a file to local storage
- POST `/api/v1/storage/upload-data` - Upload JSON data to local storage
- GET `/api/v1/storage/list-files` - List files in local storage
- GET `/api/v1/storage/download/{filename}` - Download a file from local storage

## Stopping the Application

### Docker
Press `Ctrl+C` in the terminal where docker-compose is running, or run:
```bash
docker-compose down
```

### Manual Setup
Press `Ctrl+C` in both the backend and frontend terminals to stop the servers.