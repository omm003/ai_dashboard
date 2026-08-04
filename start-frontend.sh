#!/bin/bash
echo "======================================"
echo "  AI Analytics Dashboard - Frontend"
echo "======================================"
cd frontend

echo ""
echo "[1/2] Installing npm packages..."
npm install

echo ""
echo "[2/2] Starting Angular dev server on http://localhost:4200"
echo ""
npm start
