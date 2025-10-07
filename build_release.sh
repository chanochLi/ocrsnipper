#!/bin/bash

# OCRSnipper Release Build Script
# Creates a complete macOS application bundle and DMG installer

set -e  # Exit on any error

echo "=== OCRSnipper Release Build ==="

# Check dependencies
echo "Checking dependencies..."
if ! command -v tesseract &> /dev/null; then
    echo "Error: Tesseract is not installed. Please install it with: brew install tesseract"
    exit 1
fi

if ! command -v uv &> /dev/null; then
    echo "Error: uv is not installed. Please install it first."
    exit 1
fi

# Clean previous builds
echo "Cleaning previous builds..."
rm -rf build dist __pycache__ *.pyc
rm -f icon_*.png OCRSnipper.icns

# Create app icon
echo "Creating app icon..."
uv run python create_icon.py

# Install dependencies
echo "Installing dependencies..."
uv sync

# Build the app
echo "Building macOS app..."
uv run pyinstaller OCRSnipper.spec --clean --noconfirm

# Verify app was created
if [ ! -d "dist/OCRSnipper.app" ]; then
    echo "Error: App bundle was not created"
    exit 1
fi

echo "App bundle created: dist/OCRSnipper.app"

# Create DMG
echo "Creating DMG installer..."
APP_PATH="dist/OCRSnipper.app"
DMG_PATH="dist/OCRSnipper.dmg"
TEMP_DIR=$(mktemp -d)

# Copy app to temp directory
cp -R "$APP_PATH" "$TEMP_DIR/"

# Create Applications symlink
ln -s /Applications "$TEMP_DIR/Applications"

# Create DMG
hdiutil create -volname "OCR Snipper" -srcfolder "$TEMP_DIR" -ov -format UDZO "$DMG_PATH"

# Clean up temp directory
rm -rf "$TEMP_DIR"

echo "DMG created: $DMG_PATH"

# Show file sizes
echo ""
echo "Build complete!"
echo "App bundle size: $(du -sh dist/OCRSnipper.app | cut -f1)"
echo "DMG size: $(du -sh dist/OCRSnipper.dmg | cut -f1)"

echo ""
echo "To install:"
echo "1. Drag OCRSnipper.app to /Applications"
echo "2. Or run the DMG installer"
echo ""
echo "Note: You may need to allow the app in System Preferences > Security & Privacy"
