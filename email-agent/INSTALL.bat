@echo off
echo.
echo ========================================
echo    BULK EMAIL SENDER - INSTALLER
echo ========================================
echo.
echo This will install the required components for the Email Sender app.
echo Please make sure you have Python installed first!
echo.
pause

echo.
echo [1/3] Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo ❌ ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python first:
    echo 1. Go to: https://www.python.org/downloads/
    echo 2. Download and install Python
    echo 3. Make sure to check "Add Python to PATH" during installation
    echo 4. Restart your computer
    echo 5. Run this installer again
    echo.
    pause
    exit /b 1
)
echo ✅ Python is installed

echo.
echo [2/3] Installing required packages...
echo This may take a few minutes...
echo.
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo.
    echo ❌ ERROR: Failed to install packages
    echo Please check your internet connection and try again.
    echo.
    pause
    exit /b 1
)

echo.
echo [3/3] Verifying installation...
python verify_dependencies.py
if %errorlevel% neq 0 (
    echo.
    echo ❌ ERROR: Installation verification failed
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo    ✅ INSTALLATION COMPLETE!
echo ========================================
echo.
echo Next steps:
echo 1. Read the INSTALLATION_GUIDE.md file
echo 2. Set up your Gmail App Password
echo 3. Prepare your contact list (CSV file)
echo 4. Create your email template (Word document)
echo 5. Double-click "run_email_sender.bat" to start the app
echo.
echo For help, see INSTALLATION_GUIDE.md
echo.
pause 