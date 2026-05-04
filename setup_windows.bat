@echo off
REM ============================================================
REM Panel Data Enrollment Analysis - Quick Start Script (Windows)
REM ============================================================

echo.
echo ╔══════════════════════════════════════════════════════════╗
echo ║   Panel Data Enrollment Analysis - Windows Setup        ║
echo ║   2006-2026 Forecast with Ensemble Models               ║
echo ╚══════════════════════════════════════════════════════════╝
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Error: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

echo ✅ Python is installed
python --version

REM Create virtual environment (optional but recommended)
echo.
echo 📦 Setting up environment...
if exist "venv" (
    echo Virtual environment already exists, skipping creation...
) else (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ⚠️  Could not create virtual environment, continuing without it...
    ) else (
        echo ✅ Virtual environment created
        call venv\Scripts\activate.bat
    )
)

REM Install dependencies
echo.
echo 🔧 Installing dependencies from requirements.txt...
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt

if errorlevel 1 (
    echo ❌ Error: Failed to install dependencies
    pause
    exit /b 1
)

echo ✅ Dependencies installed successfully

REM Run Jupyter notebooks (optional - can be done manually)
echo.
echo.
echo ╔══════════════════════════════════════════════════════════╗
echo ║   Next Steps:                                            ║
echo ╚══════════════════════════════════════════════════════════╝
echo.
echo Option 1: Run Notebooks Manually (Recommended for first time)
echo   1. Open Jupyter Notebook:
echo      jupyter notebook
echo   2. Navigate to notebooks/ folder
echo   3. Run notebooks in order:
echo      - 01_EDA_and_Preprocessing.ipynb
echo      - 02_Ensemble_Models_Training.ipynb
echo      - 03_2026_Predictions.ipynb
echo.
echo Option 2: Launch Dashboard Directly
echo   streamlit run app_dashboard.py
echo.
echo Option 3: Run Everything Automatically (Python only)
echo   python setup_and_run.py
echo.
echo ╔══════════════════════════════════════════════════════════╗
echo ║   View Results:                                          ║
echo ╚══════════════════════════════════════════════════════════╝
echo.
echo 📊 Main Output: models/predictions_2026.csv
echo 📊 Dashboard: http://localhost:8501 (after running streamlit)
echo 📊 Visualizations: visualizations/ folder
echo 📊 Documentation: README.md
echo.
pause
