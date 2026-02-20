@echo off
REM MCP Security Challenges - Complete Setup Script for Windows
REM This script installs all dependencies and sets up the complete environment

setlocal enabledelayedexpansion

color 0A
echo.
echo ========================================
echo MCP Security Challenges - Setup Script
echo ========================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org
    pause
    exit /b 1
)

echo [OK] Python is installed
echo.

REM Install Python dependencies
echo [*] Installing Python dependencies...
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install Python dependencies
    pause
    exit /b 1
)
echo [OK] Python dependencies installed
echo.

REM Check if Docker is installed (for OpenWebUI)
docker --version >nul 2>&1
if errorlevel 1 (
    echo [WARNING] Docker is not installed
    echo OpenWebUI requires Docker. Install from https://www.docker.com
    echo You can still run the challenge servers without it
    echo.
) else (
    echo [OK] Docker is installed
    echo.
)

REM Check if Ollama is installed
if exist "C:\Program Files\Ollama\ollama.exe" (
    echo [OK] Ollama is installed
) else if exist "C:\Users\%USERNAME%\AppData\Local\Programs\Ollama\ollama.exe" (
    echo [OK] Ollama is installed
) else (
    echo [WARNING] Ollama is not installed
    echo Download from https://ollama.ai
    echo.
)

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next Steps:
echo.
echo 1. Install Ollama (if not already installed):
echo    Download from https://ollama.ai
echo    Then pull the model: ollama pull qwen:7b
echo.
echo 2. Start OpenWebUI (in one terminal):
echo    start_openwebui.bat
echo.
echo 3. Start all challenge servers (in another terminal):
echo    start_all_servers.bat
echo.
echo 4. Configure MCP servers (in a third terminal):
echo    setup_mcp_servers.bat
echo.
echo 5. Access OpenWebUI:
echo    http://localhost:3000
echo.
echo ========================================
echo.

pause
