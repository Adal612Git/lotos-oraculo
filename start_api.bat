@echo off
echo Starting El Oraculo Determinista API Server...
echo.
echo API will be available at: http://localhost:8000
echo Interactive docs at: http://localhost:8000/docs
echo.
cd backend
python -m api.main
