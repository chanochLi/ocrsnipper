#!/bin/bash

# OCRSnipper Launcher Script
# This script helps launch the OCRSnipper application

echo "Starting OCRSnipper..."

# Check if Tesseract is installed
if ! command -v tesseract &> /dev/null; then
    echo "Error: Tesseract is not installed."
    echo "Please install it using: brew install tesseract"
    exit 1
fi

# Check if required language packs are available
echo "Checking Tesseract language packs..."
if ! tesseract --list-langs | grep -q "eng\|chi_sim\|jpn"; then
    echo "Warning: Some language packs may be missing."
    echo "For best results, install all languages: brew install tesseract --with-all-languages"
    echo "Available languages:"
    tesseract --list-langs
    echo ""
fi

# Check if dependencies are installed
if ! python -c "import pystray, PIL, pytesseract" &> /dev/null; then
    echo "Installing dependencies..."
    uv sync
fi

# Run the application
echo "Launching OCRSnipper..."
uv run python main.py

