#!/bin/bash

# Run backend in background, redirect logs to file
source .venv/bin/activate
uvicorn main:app --reload > backend.log 2>&1 &
#BACKEND_PID=$!

# Run frontend (Gradio) in background
python3 frontend.py > frontend.log 2>&1 &
#FRONTEND_PID=$!


