@echo off
echo ========================================
echo AI Service Recommendation Agent
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
echo.

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt
echo.

REM Check if .env exists
if not exist ".env" (
    echo Creating .env file from template...
    copy .env.example .env
    echo Please edit .env file with your MongoDB connection details
    echo.
    pause
)

REM Seed database
echo.
echo Do you want to seed the database with sample data? (Y/N)
set /p seed="Enter choice: "
if /i "%seed%"=="Y" (
    echo Seeding database...
    python seed_data.py
    echo.
)

REM Start the API
echo.
echo Starting API server...
echo API will be available at http://localhost:8000
echo Press Ctrl+C to stop the server
echo.
python main.py

pause
