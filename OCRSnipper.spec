# -*- mode: python ; coding: utf-8 -*-

import sys
import os
from PyInstaller.utils.hooks import collect_data_files

# Collect data files for pystray and other packages
datas = []
datas += collect_data_files('pystray')
datas += collect_data_files('PIL')

# Hidden imports for macOS frameworks
hiddenimports = [
    'pystray._win32',
    'pystray._darwin',
    'pystray._xorg',
    'AppKit',
    'Quartz',
    'ApplicationServices',
    'Foundation',
    'Cocoa',
    'tkinter',
    'tkinter.ttk',
    'tkinter.messagebox',
    'tkinter.filedialog',
    'PIL._tkinter_finder',
]

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=None,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=None)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='OCRSnipper',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,  # Set to False for GUI app
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='OCRSnipper.icns',
)

# Create macOS app bundle
app = BUNDLE(
    exe,
    name='OCRSnipper.app',
    icon='OCRSnipper.icns',
    bundle_identifier='com.ocrsnipper.app',
    info_plist={
        'CFBundleName': 'OCRSnipper',
        'CFBundleDisplayName': 'OCR Snipper',
        'CFBundleVersion': '0.1.0',
        'CFBundleShortVersionString': '0.1.0',
        'CFBundleIdentifier': 'com.ocrsnipper.app',
        'NSHighResolutionCapable': True,
        'LSUIElement': True,  # This makes it a background app (no dock icon)
        'NSAppleScriptEnabled': True,  # Enable AppleScript for notifications
        'NSUserNotificationAlertStyle': 'alert',  # Request notification permissions
        'NSHumanReadableCopyright': 'Copyright © 2024 OCRSnipper. All rights reserved.',
    },
)
