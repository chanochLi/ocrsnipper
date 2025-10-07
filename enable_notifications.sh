#!/bin/bash

# OCRSnipper Notification Setup Script for macOS 15.7.1

echo "🔔 OCRSnipper Notification Setup for macOS 15.7.1"
echo "=================================================="
echo ""

echo "📱 Step-by-step instructions:"
echo ""
echo "1. First, run OCRSnipper at least once to register it with the system"
echo "2. Open System Settings (not System Preferences)"
echo "3. Go to 'Notifications & Focus'"
echo "4. Look for 'OCRSnipper' in the app list"
echo "5. If not found, try running the app again"
echo "6. Enable 'Allow Notifications'"
echo "7. Set alert style to 'Banners' or 'Alerts'"
echo "8. Enable 'Show in Notification Center'"
echo ""

echo "🚀 Opening System Settings..."
open "x-apple.systempreferences:com.apple.preference.notifications"

echo ""
echo "💡 If notifications still don't work:"
echo "   - The app will use sound alerts as fallback"
echo "   - Check Console.app for OCRSnipper messages"
echo "   - Try restarting the app after enabling notifications"
echo ""
echo "✅ Setup complete! Test notifications in the OCRSnipper menu."
