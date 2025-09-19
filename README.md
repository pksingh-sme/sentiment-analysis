# AI-Powered Sentiment Analyzer

An end-to-end ML application to classify customer feedback as positive/negative/neutral, using PyTorch for fine-tuning BERT models. Integrated with React dashboard for real-time results and exportable reports.

## Features

- **Real-time Sentiment Analysis**: Classify customer feedback as positive, negative, or neutral
- **Batch Processing**: Analyze multiple feedback texts simultaneously
- **Interactive Dashboard**: User-friendly React interface with tab-based navigation
- **Data Visualization**: Chart.js integration for sentiment distribution visualization
- **Local Data Storage**: Save analysis results to local JSON files
- **RESTful API**: Well-documented API endpoints for integration
- **Docker Support**: Containerized deployment for easy setup

## Tech Stack

- **Backend**: Python, FastAPI, PyTorch, Transformers (Hugging Face)
- **Frontend**: React, TypeScript, Chart.js
- **Storage**: Local File System
- **Deployment**: Docker, Docker Compose

## Prerequisites

- Python 3.8+
- Node.js 14+
- Docker (optional but recommended)

## Quick Start

### Using Docker (Recommended)

```bash
docker-compose up
```

Access the application:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

### Manual Setup

1. **Backend Setup**:
   ```bash
   cd backend
   pip install -r requirements.txt
   uvicorn app.main:app --reload
   ```

2. **Frontend Setup**:
   ```bash
   cd frontend
   npm install
   npm start
   ```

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

## Project Structure

```
├── backend/
│   ├── app/
│   │   ├── main.py                 # FastAPI application entry point
│   │   ├── models/                 # Pydantic models for request/response validation
│   │   ├── routers/                # API route handlers
│   │   └── services/               # Business logic implementations
│   ├── requirements.txt            # Python dependencies
│   └── Dockerfile                  # Backend Docker configuration
├── frontend/
│   ├── src/
│   │   ├── components/             # React components
│   │   ├── services/               # API service files
│   │   └── App.tsx                 # Main App component
│   ├── package.json                # Node.js dependencies
│   └── Dockerfile                  # Frontend Docker configuration
├── data/                           # Local storage directory
├── docker-compose.yml              # Docker Compose configuration
└── README.md                       # Project documentation
```

## Usage

### Single Text Analysis
1. Navigate to the application in your browser (http://localhost:3000)
2. Ensure you're on the "Single Analysis" tab
3. Enter customer feedback in the text area
4. Click "Analyze Sentiment"
5. View the results showing sentiment classification and confidence score

### Batch Text Analysis
1. Navigate to the application in your browser (http://localhost:3000)
2. Switch to the "Batch Analysis" tab
3. Enter multiple feedback texts in the provided text areas
4. Add more text areas using the "Add Another Text" button
5. Click "Analyze All Sentiments"
6. View the results for all texts in a consolidated view

## Development

### Backend Development
```bash
cd backend
# Install dependencies
pip install -r requirements.txt
# Run development server
uvicorn app.main:app --reload
```

### Frontend Development
```bash
cd frontend
# Install dependencies
npm install
# Run development server
npm start
```

## Testing

Run the verification script to check if all components are properly set up:
```bash
python verify_setup.py
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a pull request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- [Hugging Face Transformers](https://github.com/huggingface/transformers) for the BERT model
- [FastAPI](https://fastapi.tiangolo.com/) for the backend framework
- [React](https://reactjs.org/) for the frontend framework