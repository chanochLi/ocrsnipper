#!/usr/bin/env python3
"""
Create app icon for OCRSnipper
"""

import os
import shutil
import subprocess
from PIL import Image, ImageDraw

def create_app_icon():
    """Create a 512x512 app icon"""
    # Create a 512x512 icon
    size = 512
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Draw background circle
    margin = 50
    draw.ellipse([margin, margin, size-margin, size-margin], 
                 fill=(50, 150, 255, 255), outline=(30, 100, 200, 255), width=8)
    
    # Draw the text-height symbol (scaled up)
    center_x, center_y = size // 2, size // 2
    scale = size // 16  # Scale factor from 16x16 to 512x512
    
    # Draw "T" shape
    t_width = 4 * scale
    t_height = 9 * scale
    t_thickness = 1 * scale
    
    # Top bar of T
    draw.rectangle([center_x - t_width//2, center_y - t_height//2, 
                   center_x + t_width//2, center_y - t_height//2 + t_thickness], 
                   fill=(255, 255, 255, 255))
    
    # Stem of T
    draw.rectangle([center_x - t_thickness//2, center_y - t_height//2, 
                   center_x + t_thickness//2, center_y + t_height//2], 
                   fill=(255, 255, 255, 255))
    
    # Draw up/down arrows
    arrow_size = 2 * scale
    
    # Up arrow (left side)
    up_arrow_y = center_y - t_height//4
    draw.polygon([(center_x - 3*scale, up_arrow_y), 
                  (center_x - 1*scale, up_arrow_y - arrow_size), 
                  (center_x + 1*scale, up_arrow_y)], 
                 fill=(255, 255, 255, 255))
    draw.rectangle([center_x - 1*scale, up_arrow_y, 
                   center_x + 1*scale, up_arrow_y + arrow_size], 
                   fill=(255, 255, 255, 255))
    
    # Down arrow (right side)
    down_arrow_y = center_y + t_height//4
    draw.polygon([(center_x - 1*scale, down_arrow_y), 
                  (center_x + 1*scale, down_arrow_y + arrow_size), 
                  (center_x + 3*scale, down_arrow_y)], 
                 fill=(255, 255, 255, 255))
    draw.rectangle([center_x + 1*scale, down_arrow_y - arrow_size, 
                   center_x + 3*scale, down_arrow_y], 
                   fill=(255, 255, 255, 255))
    
    return img

def create_icon_set():
    """Create icons in various sizes"""
    base_icon = create_app_icon()
    
    # Create icon set directory structure
    iconset_dir = "OCRSnipper.iconset"
    os.makedirs(iconset_dir, exist_ok=True)
    
    # Create different sizes for macOS with proper naming
    icon_sizes = [
        (16, "icon_16x16.png"),
        (32, "icon_16x16@2x.png"),
        (32, "icon_32x32.png"),
        (64, "icon_32x32@2x.png"),
        (128, "icon_128x128.png"),
        (256, "icon_128x128@2x.png"),
        (256, "icon_256x256.png"),
        (512, "icon_256x256@2x.png"),
        (512, "icon_512x512.png"),
        (1024, "icon_512x512@2x.png"),
    ]
    
    for size, filename in icon_sizes:
        resized = base_icon.resize((size, size), Image.Resampling.LANCZOS)
        filepath = os.path.join(iconset_dir, filename)
        resized.save(filepath)
        print(f"Created {filepath}")
    
    # Create .icns file for macOS
    print("Creating .icns file...")
    subprocess.run([
        'iconutil', '-c', 'icns', 
        '-o', 'OCRSnipper.icns',
        iconset_dir
    ], check=True)
    
    # Clean up iconset directory
    shutil.rmtree(iconset_dir)
    print("Created OCRSnipper.icns")

if __name__ == "__main__":
    import subprocess
    create_icon_set()
