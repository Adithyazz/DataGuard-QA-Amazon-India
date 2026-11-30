@echo off
title DataGuard QA - Beginner Setup
echo ==========================================
echo       SHOPFLOW DATAOPS - START HERE
echo ==========================================
echo.
echo This project uses MySQL 8 only.
echo Make sure MySQL Server 8 and Python are installed.
echo.
echo Creating Python virtual environment...
if not exist .venv python -m venv .venv
call .venv\Scripts\activate
echo.
echo Installing project packages...
python -m pip install --upgrade pip
pip install -r requirements.txt
echo.
echo Setup complete.
echo Next, follow README.md to configure MySQL and add the Olist CSV files.
echo.
pause
