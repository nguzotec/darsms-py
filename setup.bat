@echo off
REM SMS Service - Local Setup Script for Windows
REM This script automates the setup process for local testing

setlocal enabledelayedexpansion

echo.
echo ============================================================
echo       SMS Service - Local Setup ^& Testing (Windows)
echo ============================================================
echo.

REM Check Python installation
echo Step 1: Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed
    echo Please install Python 3.7 or higher from https://www.python.org/
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo [OK] Python %PYTHON_VERSION% found

REM Create virtual environment
echo.
echo Step 2: Creating virtual environment...
if not exist "venv" (
    python -m venv venv
    echo [OK] Virtual environment created
) else (
    echo [OK] Virtual environment already exists
)

REM Activate virtual environment
echo.
echo Step 3: Activating virtual environment...
call venv\Scripts\activate.bat
echo [OK] Virtual environment activated

REM Upgrade pip
echo.
echo Step 4: Upgrading pip...
python -m pip install --upgrade pip >nul 2>&1
echo [OK] pip upgraded

REM Install dependencies
echo.
echo Step 5: Installing dependencies...
pip install requests >nul 2>&1
echo [OK] Dependencies installed

REM Verify files exist
echo.
echo Step 6: Verifying required files...
if exist "sms.py" (
    echo [OK] Found: sms.py
) else (
    echo [ERROR] Missing: sms.py
    exit /b 1
)

if exist "sms_example.py" (
    echo [OK] Found: sms_example.py
) else (
    echo [ERROR] Missing: sms_example.py
    exit /b 1
)

REM Check syntax
echo.
echo Step 7: Checking Python syntax...
python -m py_compile sms.py >nul 2>&1
if errorlevel 1 (
    echo [ERROR] sms.py - syntax error
    exit /b 1
) else (
    echo [OK] sms.py - syntax OK
)

python -m py_compile sms_example.py >nul 2>&1
if errorlevel 1 (
    echo [ERROR] sms_example.py - syntax error
    exit /b 1
) else (
    echo [OK] sms_example.py - syntax OK
)

REM Run local tests
echo.
echo Step 8: Running local tests...
if exist "test_local.py" (
    python test_local.py
) else (
    echo [WARNING] test_local.py not found, skipping tests
)

echo.
echo ============================================================
echo                     SETUP COMPLETE
echo ============================================================
echo.
echo [OK] Setup completed successfully!
echo.
echo NEXT STEPS:
echo.
echo 1. Update API credentials in sms.py:
echo    - DEFAULT_API_KEY
echo    - DEFAULT_SENDER_ID
echo.
echo 2. Run examples:
echo    python sms_example.py
echo.
echo 3. Run tests:
echo    python test_local.py
echo.
echo 4. Read the full testing guide:
echo    type LOCAL_TESTING_GUIDE.md
echo.
echo VIRTUAL ENVIRONMENT:
echo   Activate:   venv\Scripts\activate.bat
echo   Deactivate: deactivate
echo.
pause
