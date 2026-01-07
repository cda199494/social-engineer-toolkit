#!/bin/bash

# AI Storage Server Startup Script

echo "=========================================="
echo "   AI Storage Server - Starting Up"
echo "=========================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python3 is not installed!"
    echo "Please install Python3 first."
    exit 1
fi

# Check if required packages are installed
echo "Checking dependencies..."
python3 -c "import flask, psutil" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Installing required packages..."
    pip install flask psutil
fi

# Create storage directory if it doesn't exist
mkdir -p ai_storage

echo ""
echo "Starting server..."
echo "=========================================="
echo ""

# Start the server
python3 storage_server.py
