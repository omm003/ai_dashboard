#!/bin/bash
echo "======================================"
echo "  AI Analytics Dashboard - Backend"
echo "======================================"
cd backend

echo ""
echo "[1/3] Creating Python virtual environment..."
python3 -m venv venv
source venv/bin/activate

echo ""
echo "[2/3] Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "[3/3] Downloading NLTK data..."
python3 -c "import nltk; nltk.download('punkt'); nltk.download('averaged_perceptron_tagger')" 2>/dev/null || true

echo ""
echo "Starting FastAPI server on http://localhost:8000"
echo "API Docs: http://localhost:8000/docs"
echo ""
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
