@echo off
echo ========================================
echo AI-Powered Sentiment Analyzer
echo ========================================

echo Installing frontend dependencies...
cd frontend
call npm install
if %errorlevel% neq 0 (
    echo Error installing frontend dependencies!
    pause
    exit /b %errorlevel%
)
cd ..

echo Installing backend dependencies...
cd backend
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Error installing backend dependencies!
    pause
    exit /b %errorlevel%
)
cd ..

echo Starting backend server...
cd backend
start "Backend" cmd /k "uvicorn app.main:app --reload"
cd ..

timeout /t 5 /nobreak >nul

echo Starting frontend server...
cd frontend
start "Frontend" cmd /k "npm start"
cd ..

echo.
echo ========================================
echo Servers started successfully!
echo.
echo Frontend: http://localhost:3000
echo Backend API: http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo.
echo NOTE: It may take a minute for both servers to fully start.
echo ========================================
echo.

pause