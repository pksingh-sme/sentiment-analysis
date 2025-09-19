# Sentiment Analyzer Frontend

This is the frontend dashboard for the AI-Powered Sentiment Analyzer application, built with React and TypeScript.

## Features

- Real-time sentiment analysis
- Interactive dashboard with visualizations
- Report generation and export
- File upload capabilities

## Tech Stack

- React 18
- TypeScript
- Chart.js
- Axios

## Setup

1. Install dependencies:
   ```bash
   npm install
   ```

2. Start the development server:
   ```bash
   npm start
   ```

3. Build for production:
   ```bash
   npm run build
   ```

## Environment Variables

- `REACT_APP_API_URL` - Backend API URL (default: http://localhost:8000/api/v1)

## Project Structure

```
src/
├── components/          # React components
├── services/            # API service files
├── App.tsx             # Main App component
├── index.tsx           # Entry point
└── index.css           # Global styles
```