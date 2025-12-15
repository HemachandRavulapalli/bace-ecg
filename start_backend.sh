#!/bin/bash
echo "🐍 Starting Backend Service..."
export PYTHONPATH=$PYTHONPATH:$(pwd)/src
uvicorn src.app.main:app --host 0.0.0.0 --port 8000 --reload
