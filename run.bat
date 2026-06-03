@echo off
setlocal ENABLEEXTENSIONS ENABLEDELAYEDEXPANSION

REM Go to the script's directory
cd /d "%~dp0"

REM Choose Python interpreter: prefer 'py -3' on Windows, else fallback to 'python'
py -3 -c "import sys" >nul 2>&1
if %errorlevel%==0 (
  set "PYCMD=py -3"
) else (
  python -c "import sys" >nul 2>&1
  if %errorlevel%==0 (
    set "PYCMD=python"
  ) else (
    echo Python 3 not found. Please install Python 3 and try again.
    echo https://www.python.org/downloads/
    exit /b 1
  )
)

echo Running game...
%PYCMD% main.py
set EXITCODE=%errorlevel%

exit /b %EXITCODE%
