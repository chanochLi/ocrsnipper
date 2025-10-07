import pystray
import threading
import time
from PIL import Image, ImageTk
import tkinter as tk
from tkinter import messagebox
import pytesseract
import subprocess
import sys
import os
from AppKit import NSWorkspace, NSScreen
from Quartz import CGWindowListCopyWindowInfo, kCGWindowListOptionOnScreenOnly, kCGNullWindowID
import io
import shutil


class OCRSnipper:
    def __init__(self):
        self.icon = None
        self.running = True
        self.tesseract_path = self._find_tesseract()
        self._configure_tesseract()
    
    def _find_tesseract(self):
        """Find Tesseract executable path"""
        # Common paths for Tesseract on macOS
        possible_paths = [
            '/usr/local/bin/tesseract',
            '/opt/homebrew/bin/tesseract',
            '/usr/bin/tesseract',
            shutil.which('tesseract')
        ]
        
        for path in possible_paths:
            if path and os.path.exists(path):
                print(f"Found Tesseract at: {path}")
                return path
        
        # Try to find using which command
        try:
            result = subprocess.run(['which', 'tesseract'], capture_output=True, text=True)
            if result.returncode == 0:
                path = result.stdout.strip()
                if os.path.exists(path):
                    print(f"Found Tesseract at: {path}")
                    return path
        except Exception:
            pass
        
        print("Warning: Tesseract not found in common paths")
        return None
    
    def _configure_tesseract(self):
        """Configure pytesseract with the found Tesseract path"""
        if self.tesseract_path:
            pytesseract.pytesseract.tesseract_cmd = self.tesseract_path
            print(f"Configured pytesseract to use: {self.tesseract_path}")
        else:
            print("Warning: Tesseract path not configured")
        
    def create_icon(self):
        """Create a simple icon for the menu bar"""
        # Create a 16x16 icon resembling a text-height symbol
        img = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
        from PIL import ImageDraw
        draw = ImageDraw.Draw(img)
        
        # Draw a stylized "T" centered with white foreground
        draw.rectangle([6, 3, 10, 4], fill=(255, 255, 255, 255))  # top bar of T
        draw.rectangle([7, 4, 9, 12], fill=(255, 255, 255, 255))  # stem of T
        
        # Draw up/down arrows to suggest text height adjustment
        # Up arrow (left side)
        draw.polygon([(2, 6), (4, 4), (6, 6)], fill=(255, 255, 255, 255))
        draw.rectangle([4, 6, 4, 10], fill=(255, 255, 255, 255))
        # Down arrow (right side)
        draw.polygon([(10, 10), (12, 12), (14, 10)], fill=(255, 255, 255, 255))
        draw.rectangle([12, 6, 12, 10], fill=(255, 255, 255, 255))
        
        return img
    
    def capture_screen_area(self):
        """Trigger interactive macOS screen selection and OCR in a worker thread"""
        worker = threading.Thread(target=self._do_interactive_capture, daemon=True)
        worker.start()

    def _do_interactive_capture(self):
        try:
            if self.icon:
                self.icon.visible = False
            temp_file = "/tmp/ocr_screenshot.png"
            # Remove existing temp file if present
            try:
                if os.path.exists(temp_file):
                    os.remove(temp_file)
            except Exception:
                pass
            
            # Use macOS interactive selection; -i shows crosshair, -o no UI sounds, -x no shadow
            cmd = f"screencapture -i -o -x {temp_file}"
            result = subprocess.run(cmd, shell=True)
            
            # If user cancels, file won't exist or returncode may be non-zero
            if result.returncode != 0 or not os.path.exists(temp_file):
                if self.icon:
                    self.icon.visible = True
                return
            
            # Perform OCR on the captured image with multilingual support
            image = Image.open(temp_file)
            
            # Check if Tesseract is available
            if not self.tesseract_path:
                self.show_notification("Error", "Tesseract not found. Please install it with: brew install tesseract")
                return
            
            try:
                # Configure Tesseract for English, Chinese (Simplified), and Japanese
                # 'eng' = English, 'chi_sim' = Chinese Simplified, 'jpn' = Japanese
                text = pytesseract.image_to_string(image, lang='eng+chi_sim+jpn')
                
                if text.strip():
                    self.copy_to_clipboard(text.strip())
                    char_count = len(text.strip())
                    word_count = len(text.strip().split())
                    preview = text.strip()[:50] + "..." if len(text.strip()) > 50 else text.strip()
                    self.show_simple_feedback(f"OCR Complete! Extracted {char_count} chars, {word_count} words. Preview: {preview}")
                else:
                    self.show_simple_feedback("No text detected in the selected area")
                    
            except pytesseract.TesseractNotFoundError:
                self.show_simple_feedback("Error: Tesseract not found. Please install it with: brew install tesseract")
            except Exception as ocr_error:
                print(f"OCR Error: {ocr_error}")
                self.show_simple_feedback(f"OCR Error: Failed to process image: {str(ocr_error)}")
            
            try:
                os.remove(temp_file)
            except Exception:
                pass
        except Exception as e:
            print(f"Error in interactive capture: {e}")
            self.show_notification("Error", f"OCR failed: {str(e)}")
        finally:
            if self.icon:
                self.icon.visible = True
    
    def capture_and_ocr(self, x1, y1, x2, y2):
        """Capture screenshot of selected area and perform OCR"""
        try:
            # Ensure coordinates are in correct order
            left = min(x1, x2)
            top = min(y1, y2)
            width = abs(x2 - x1)
            height = abs(y2 - y1)
            
            # Use screencapture command to capture the area
            temp_file = "/tmp/ocr_screenshot.png"
            cmd = f"screencapture -R {left},{top},{width},{height} {temp_file}"
            subprocess.run(cmd, shell=True, check=True)
            
            # Perform OCR on the captured image
            if os.path.exists(temp_file):
                image = Image.open(temp_file)
                text = pytesseract.image_to_string(image)
                
                # Copy to clipboard
                self.copy_to_clipboard(text.strip())
                
                # Clean up
                os.remove(temp_file)
                
                # Show notification
                self.show_notification("OCR Complete", f"Extracted text copied to clipboard")
            else:
                self.show_notification("Error", "Failed to capture screenshot")
                
        except Exception as e:
            print(f"Error in OCR: {e}")
            self.show_notification("Error", f"OCR failed: {str(e)}")
        finally:
            # Show the menu bar icon again
            if self.icon:
                self.icon.visible = True
    
    def copy_to_clipboard(self, text):
        """Copy text to clipboard"""
        try:
            # Use pbcopy on macOS
            process = subprocess.Popen(['pbcopy'], stdin=subprocess.PIPE)
            process.communicate(text.encode('utf-8'))
        except Exception as e:
            print(f"Error copying to clipboard: {e}")
    
    def show_simple_feedback(self, message):
        """Show simple console feedback"""
        print(f"📢 OCRSnipper: {message}")
    
    def exit_app(self):
        """Exit the application"""
        self.running = False
        if self.icon:
            self.icon.stop()
        sys.exit(0)
    
    def run(self):
        """Run the menu bar application"""
        # Create menu
        menu = pystray.Menu(
            pystray.MenuItem("Capture & OCR", self.capture_screen_area),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("Exit", self.exit_app)
        )
        
        # Create icon
        icon_image = self.create_icon()
        self.icon = pystray.Icon("OCRSnipper", icon_image, menu=menu)
        
        # Run the icon
        self.icon.run()


def main():
    app = OCRSnipper()
    app.run()


if __name__ == "__main__":
    main()
