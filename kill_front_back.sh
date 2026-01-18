#!/bin/bash

# Kill any existing backend and frontend processes
pkill -f "uvicorn main:app --reload"
pkill -f "python3 frontend.py"
