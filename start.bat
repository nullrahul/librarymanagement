@echo off
chcp 65001 >nul
cd /d "%~dp0"
title Library Management System

echo ==================================================
echo   Library Management System - Windows Launcher
echo ==================================================

set PY_CMD=python
python --version >nul 2>&1
if errorlevel 1 (
    py --version >nul 2>&1
    if errorlevel 1 (
        echo [ERROR] Python is not installed or not added to PATH!
        echo Please install Python from https://www.python.org/downloads/
        echo IMPORTANT: Check "Add python.exe to PATH" during installation.
        pause
        exit /b 1
    ) else (
        set PY_CMD=py
    )
)

echo Checking dependencies...
%PY_CMD% -c "import mysql.connector" >nul 2>&1
if errorlevel 1 (
    echo Installing mysql-connector-python...
    %PY_CMD% -m pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERROR] Failed to install mysql-connector-python.
        pause
        exit /b 1
    )
)

echo Checking database setup...
%PY_CMD% setup_db.py
if errorlevel 1 (
    echo [ERROR] Database setup failed. Please make sure MySQL Server is running.
    pause
    exit /b 1
)

echo Starting application...
%PY_CMD% main.py
pause
