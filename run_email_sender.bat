@echo off
title Bulk Email Sender
echo.
echo ========================================
echo      BULK EMAIL SENDER - LAUNCHER
echo ========================================
echo.
echo Starting the email application...
echo.

REM Check if Python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ ERROR: Python is not installed or not found
    echo.
    echo Please install Python first:
    echo 1. Go to: https://www.python.org/downloads/
    echo 2. Download and install Python
    echo 3. Make sure to check "Add Python to PATH"
    echo 4. Restart your computer and try again
    echo.
    echo For help, see INSTALLATION_GUIDE.md
    echo.
    pause
    exit /b 1
)

REM Check if dependencies are installed
python -c "import docx" >nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠️  WARNING: Dependencies not installed
    echo.
    echo Run INSTALL.bat first to install required packages.
    echo.
    set /p choice="Continue anyway? (y/n): "
    if /i not "%choice%"=="y" (
        echo.
        echo Run INSTALL.bat then try again.
        pause
        exit /b 1
    )
)

echo ✅ Python found - starting application...
echo.
echo 📧 The Email Sender GUI will open in a new window
echo 📋 Need help? Check QUICK_START.md or INSTALLATION_GUIDE.md
echo.

python email_sender_gui.py

REM If the app exits with an error
if %errorlevel% neq 0 (
    echo.
    echo ❌ Application encountered an error
    echo.
    echo Troubleshooting:
    echo 1. Check error messages above
    echo 2. Read TROUBLESHOOTING.md for solutions
    echo 3. Make sure dependencies are installed (run INSTALL.bat)
    echo.
)

echo.
echo Application closed. Press any key to exit...
pause >nul 