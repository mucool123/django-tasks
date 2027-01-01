#!/bin/bash

# Script to start PostgreSQL with Docker Compose and run Django development server

echo "Starting PostgreSQL container..."
cd /Users/mucool/Airtribe/Projects/Demo1
docker-compose up -d

echo "Waiting for PostgreSQL to be ready..."
sleep 5

echo "Installing dependencies..."
cd /Users/mucool/Airtribe/Projects/Demo1/tasks
source .venv/bin/activate
pip install -r requirements.txt

echo "Running migrations..."
python manage.py migrate

echo "Starting Django development server..."
python manage.py runserver
