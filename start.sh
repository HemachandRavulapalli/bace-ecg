#!/bin/bash

# Function to kill processes on exit
cleanup() {
    echo "Stopping services..."
    kill $(jobs -p) 2>/dev/null
    exit
}

trap cleanup SIGINT SIGTERM

echo "🚀 Starting ECG Arrhythmia Classification System..."

# Start Backend
echo "Starting Backend (Port 8000)..."
export PYTHONPATH=$PYTHONPATH:$(pwd)/src
uvicorn src.app.main:app --host 0.0.0.0 --port 8000 --reload &
BACKEND_PID=$!

# Start Frontend
echo "Starting Frontend (Port 3001)..."
cd frontend
npm run dev -- --port 3001 &
FRONTEND_PID=$!

echo "✅ Services started!"
echo "   - Backend: http://localhost:8000"
echo "   - Frontend: http://localhost:3001"
echo "Press Ctrl+C to stop."

wait
