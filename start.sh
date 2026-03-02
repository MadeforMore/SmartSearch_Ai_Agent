#!/bin/bash

echo "========================================"
echo "AI Service Recommendation Agent"
echo "========================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo ""
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo ""

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt
echo ""

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "Please edit .env file with your MongoDB connection details"
    echo ""
    read -p "Press enter to continue..."
fi

# Seed database
echo ""
read -p "Do you want to seed the database with sample data? (y/n) " seed
if [ "$seed" = "y" ] || [ "$seed" = "Y" ]; then
    echo "Seeding database..."
    python seed_data.py
    echo ""
fi

# Start the API
echo ""
echo "Starting API server..."
echo "API will be available at http://localhost:8000"
echo "Press Ctrl+C to stop the server"
echo ""
python main.py
