# Quick Start Guide

## Fixed Issues

✅ Module import error (uvicorn now uses "api.main:app")
✅ Pydantic deprecation warnings (using ConfigDict)
✅ FastAPI deprecation warnings (using lifespan)

## How to Start the API

### Option 1: Using the batch file (easiest)
```
.\start_api.bat
```

### Option 2: Manual
```
cd backend
python -m api.main
```

The API will start at: http://localhost:8000
Interactive docs at: http://localhost:8000/docs

## Test the API

Open a new terminal and run:
```
cd backend
python test_api.py
```

This will verify the API is working and show your 3 sample ideas.

## Using the API

### View all ideas
Open browser: http://localhost:8000/docs
Click on "GET /api/ideas" → "Try it out" → "Execute"

### Create a new idea
Click on "POST /api/ideas/full" → "Try it out"
Paste your idea data → "Execute"

### Analyze an idea
Click on "POST /api/analyze/{idea_id}" → "Try it out"
Enter idea_id (1, 2, or 3 for samples) → "Execute"

## Next Steps

1. Start the API with `start_api.bat`
2. Test with `python test_api.py` in a new terminal
3. Input your 32 ideas via the Swagger UI at /docs
4. Get mathematical recommendations!
