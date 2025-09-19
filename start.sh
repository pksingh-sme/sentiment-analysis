#!/bin/bash

echo "========================================"
echo "AI-Powered Sentiment Analyzer"
echo "========================================"

echo "Installing frontend dependencies..."
cd frontend
npm install
if [ $? -ne 0 ]; then
    echo "Error installing frontend dependencies!"
    exit 1
fi
cd ..

echo "Installing backend dependencies..."
cd backend
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "Error installing backend dependencies!"
    exit 1
fi
cd ..

echo "Starting backend server..."
cd backend
uvicorn app.main:app --reload &
BACKEND_PID=$!
cd ..

sleep 5

echo "Starting frontend server..."
cd frontend
npm start &
FRONTEND_PID=$!
cd ..

echo ""
echo "========================================"
echo "Servers started successfully!"
echo ""
echo "Frontend: http://localhost:3000"
echo "Backend API: http://localhost:8000"
echo "API Docs: http://localhost:8000/docs"
echo ""
echo "NOTE: It may take a minute for both servers to fully start."
echo "========================================"
echo ""

# Trap SIGINT to kill both processes
trap "kill $BACKEND_PID $FRONTEND_PID; exit 1" SIGINT

# Wait for both processes
wait $BACKEND_PID
wait $FRONTEND_PID