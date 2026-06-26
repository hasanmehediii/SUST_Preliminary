#!/bin/bash
# QueueStorm Local Deployment & Run Script
# Run this from the root (SUST_Preliminary) directory

set -e

echo "========================================"
echo " Starting QueueStorm Deployment Script "
echo "========================================"

# Navigate into the project folder
cd queuestorm

# Check if Docker is installed
if ! command -v docker &> /dev/null
then
    echo "[!] Docker could not be found. Please install Docker to run the deployment script."
    echo "[!] Alternatively, run the project natively using python."
    exit 1
fi

echo "[*] Building Docker Image (queuestorm-api)..."
docker build -t queuestorm-api .

# Check if a container with the same name is already running and stop it
if [ "$(docker ps -aq -f name=queuestorm-app)" ]; then
    echo "[*] Stopping and removing existing container..."
    docker rm -f queuestorm-app
fi

echo "[*] Starting new Docker container on port 8000..."
docker run -d -p 8000:8000 --name queuestorm-app queuestorm-api

echo "========================================"
echo " Deployment Successful! "
echo " API is running at: http://localhost:8000"
echo " API Docs available at: http://localhost:8000/docs"
echo "========================================"

echo ""
echo "To view live logs, run: docker logs -f queuestorm-app"
echo "To stop the server, run: docker stop queuestorm-app"
