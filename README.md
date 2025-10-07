# OCRSnipper

A macOS menu bar application that captures screenshots, performs OCR (Optical Character Recognition) using Tesseract, and copies the extracted text to the clipboard.

## Features

- **Menu Bar Icon**: Simple, unobtrusive icon in the macOS menu bar
- **Area Selection**: Click and drag to select any area of the screen for OCR
- **Multilingual OCR**: Uses Tesseract to extract text from captured images (English, Chinese, Japanese)
- **Clipboard Integration**: Automatically copies extracted text to clipboard
- **Notifications**: Shows completion status via macOS notifications
- **Easy Exit**: Simple exit option from the menu

## Prerequisites

Before running OCRSnipper, you need to install Tesseract OCR with language packs on your Mac:

```bash
# Install Tesseract using Homebrew
brew install tesseract

# Install language packs for Chinese and Japanese
brew install tesseract-lang

# Or install specific language packs
brew install tesseract --with-all-languages
```

**Note**: The app supports English, Chinese (Simplified), and Japanese text recognition. Make sure the language packs are installed for optimal results.

## Installation

### Option 1: Download Pre-built App (Recommended)
1. Download the latest release from the releases page
2. Open the DMG file
3. Drag OCRSnipper.app to your Applications folder
4. Launch from Applications or Spotlight

### Option 2: Build from Source
1. Clone or download this repository
2. Install dependencies using uv:

```bash
uv sync
```

3. Build the application:

```bash
# Quick build (Python script)
python3 build.py

# Or full release build (Shell script)
./build_release.sh
```

This will create:
- `dist/OCRSnipper.app` - The macOS application bundle
- `dist/OCRSnipper.dmg` - DMG installer for distribution

## Usage

1. Run the application:
```bash
uv run python main.py
```

2. Look for the OCR icon in your menu bar (top-right area of your screen)

3. Click the icon to see the menu with options:
   - **Capture & OCR**: Click this to start area selection
   - **Exit**: Quit the application

4. When you select "Capture & OCR":
   - The screen will darken with a semi-transparent overlay
   - Click and drag to select the area you want to OCR
   - Release the mouse button to capture and process the area
   - The extracted text will be copied to your clipboard
   - You'll receive a notification when complete

## How It Works

1. **Area Selection**: Uses a fullscreen transparent overlay for intuitive area selection
2. **Screenshot Capture**: Uses macOS's built-in `screencapture` command for high-quality screenshots
3. **OCR Processing**: Leverages Tesseract for accurate text recognition
4. **Clipboard Integration**: Uses macOS's `pbcopy` command for seamless clipboard integration
5. **User Feedback**: Provides notifications for successful completion or errors

## Dependencies

- `pystray`: Menu bar integration
- `pillow`: Image processing
- `pytesseract`: Tesseract OCR Python wrapper
- `pyobjc-framework-*`: macOS framework integration
- `tkinter`: GUI components (included with Python)

## Troubleshooting

### Tesseract Not Found
If you get a "TesseractNotFoundError", make sure Tesseract is installed and in your PATH:

```bash
which tesseract
# Should return something like: /usr/local/bin/tesseract
```

### Language Pack Issues
If Chinese or Japanese text recognition isn't working, verify the language packs are installed:

```bash
# Check available languages
tesseract --list-langs

# Should include: eng, chi_sim, jpn
```

If language packs are missing, reinstall with:
```bash
brew reinstall tesseract --with-all-languages
```

### Permission Issues
The app needs screen recording permissions. Go to:
System Preferences → Security & Privacy → Privacy → Screen Recording
and add your terminal or Python to the allowed applications.

### Menu Bar Icon Not Visible
Make sure the application is running and check if the icon appears in the menu bar. You may need to restart the application if it doesn't appear initially.

## Building and Distribution

### Creating a Release

To create a distributable macOS application:

1. **Build the app bundle and DMG:**
   ```bash
   ./build_release.sh
   ```

2. **Test the built app:**
   ```bash
   open dist/OCRSnipper.app
   ```

3. **Distribute:**
   - Share the `dist/OCRSnipper.dmg` file
   - Users can drag the app to Applications folder

### Code Signing (Optional)

For distribution outside the App Store, you may want to code sign the app:

```bash
# Sign the app bundle
codesign --force --deep --sign "Developer ID Application: Your Name" dist/OCRSnipper.app

# Sign the DMG
codesign --force --sign "Developer ID Application: Your Name" dist/OCRSnipper.dmg
```

### Notarization (Optional)

For macOS Gatekeeper compatibility:

```bash
# Create a zip for notarization
ditto -c -k --keepParent dist/OCRSnipper.app dist/OCRSnipper.zip

# Submit for notarization (requires Apple Developer account)
xcrun notarytool submit dist/OCRSnipper.zip --keychain-profile "notarytool-profile" --wait
```

## Development

To modify or extend the application:

1. The main logic is in `main.py`
2. The `OCRSnipper` class handles all functionality
3. Key methods:
   - `capture_screen_area()`: Handles area selection
   - `capture_and_ocr()`: Processes the screenshot and performs OCR
   - `copy_to_clipboard()`: Copies text to clipboard
   - `show_notification()`: Shows macOS notifications

### Build Files

- `OCRSnipper.spec` - PyInstaller configuration
- `build.py` - Python build script
- `build_release.sh` - Complete release build script
- `create_icon.py` - App icon generator

## License

This project is open source. Feel free to modify and distribute as needed.
