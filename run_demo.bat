@echo off
setlocal
cd /d "%~dp0"
echo Running from: %CD%

if not exist .venv (
    echo Creating virtual environment...
    py -m venv .venv
)

if not exist .venv\Scripts\python.exe (
    echo Python virtual environment was not created correctly.
    echo Expected path: %CD%\.venv\Scripts\python.exe
    exit /b 1
)

echo Using Python: %CD%\.venv\Scripts\python.exe

"%CD%\.venv\Scripts\python.exe" -m pip install -r requirements.txt
"%CD%\.venv\Scripts\python.exe" "%CD%\src\pyspark_demo.py"