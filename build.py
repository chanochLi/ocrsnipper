#!/usr/bin/env python3
"""
Build script for OCRSnipper macOS application
Creates a standalone .app bundle and optionally a DMG installer
"""

import os
import sys
import subprocess
import shutil
import tempfile
from pathlib import Path

def run_command(cmd, cwd=None):
    """Run a command and return success status"""
    print(f"Running: {cmd}")
    result = subprocess.run(cmd, shell=True, cwd=cwd)
    return result.returncode == 0

def check_dependencies():
    """Check if required tools are installed"""
    print("Checking dependencies...")
    
    # Check if Tesseract is installed
    if not run_command("which tesseract"):
        print("Error: Tesseract is not installed. Please install it with: brew install tesseract")
        return False
    
    # Check if uv is available
    if not run_command("which uv"):
        print("Error: uv is not installed. Please install it first.")
        return False
    
    return True

def clean_build():
    """Clean previous build artifacts"""
    print("Cleaning previous builds...")
    dirs_to_clean = ['build', 'dist', '__pycache__']
    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            shutil.rmtree(dir_name)
            print(f"Removed {dir_name}")

def install_dependencies():
    """Install Python dependencies"""
    print("Installing dependencies...")
    if not run_command("uv sync"):
        print("Error: Failed to install dependencies")
        return False
    return True

def build_app():
    """Build the macOS app using PyInstaller"""
    print("Building macOS app...")
    
    # Use uv to run PyInstaller
    cmd = "uv run pyinstaller OCRSnipper.spec --clean --noconfirm"
    if not run_command(cmd):
        print("Error: Failed to build app")
        return False
    
    return True

def create_dmg():
    """Create a DMG installer"""
    print("Creating DMG installer...")
    
    app_path = "dist/OCRSnipper.app"
    dmg_path = "dist/OCRSnipper.dmg"
    
    if not os.path.exists(app_path):
        print("Error: App bundle not found")
        return False
    
    # Create a temporary directory for DMG contents
    with tempfile.TemporaryDirectory() as temp_dir:
        # Copy app to temp directory
        shutil.copytree(app_path, os.path.join(temp_dir, "OCRSnipper.app"))
        
        # Create Applications symlink
        os.symlink("/Applications", os.path.join(temp_dir, "Applications"))
        
        # Create DMG
        cmd = f'hdiutil create -volname "OCR Snipper" -srcfolder "{temp_dir}" -ov -format UDZO "{dmg_path}"'
        if not run_command(cmd):
            print("Error: Failed to create DMG")
            return False
    
    print(f"DMG created: {dmg_path}")
    return True

def main():
    """Main build process"""
    print("=== OCRSnipper Build Script ===")
    
    if not check_dependencies():
        sys.exit(1)
    
    clean_build()
    
    if not install_dependencies():
        sys.exit(1)
    
    if not build_app():
        sys.exit(1)
    
    print("\n=== Build Complete ===")
    print("App bundle created: dist/OCRSnipper.app")
    
    # Ask if user wants to create DMG
    create_dmg_choice = input("\nCreate DMG installer? (y/n): ").lower().strip()
    if create_dmg_choice in ['y', 'yes']:
        if create_dmg():
            print("DMG installer created: dist/OCRSnipper.dmg")
        else:
            print("Failed to create DMG installer")
    
    print("\nTo install:")
    print("1. Drag OCRSnipper.app to /Applications")
    print("2. Or run the DMG installer")
    print("\nNote: You may need to allow the app in System Preferences > Security & Privacy")

if __name__ == "__main__":
    main()
