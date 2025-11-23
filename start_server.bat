@echo off
echo ============================================
echo   Starting Backend + Streamlit Frontend...
echo ============================================

REM ---- Start Backend in new CMD window ----
start "GenAI Backend" cmd /k "cd /d C:\Users\suraj\Desktop\Gen-Ai\P!\backend && call .venv\Scripts\activate && python main.py"

REM Give backend 2 seconds to boot
timeout 2 >nul

REM ---- Start Streamlit Frontend in new CMD window ----
start "GenAI Frontend" cmd /k "cd /d C:\Users\suraj\Desktop\Gen-Ai\P!\backend && streamlit run streamlit_app.py"

echo.
echo Both windows started!
echo Backend -> http://127.0.0.1:8000
echo Streamlit -> opens automatically in browser
echo.

pause
