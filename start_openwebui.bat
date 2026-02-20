@echo off
REM Start OpenWebUI Docker Container

echo.
echo ========================================
echo Starting OpenWebUI
echo ========================================
echo.

REM Check if Docker is running
docker ps >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Docker is not running
    echo Please start Docker Desktop first
    pause
    exit /b 1
)

echo [*] Checking for existing OpenWebUI container...
docker ps -a | findstr "open-webui" >nul
if !errorlevel! equ 0 (
    echo [*] Found existing OpenWebUI container, removing...
    docker stop open-webui >nul 2>&1
    docker rm open-webui >nul 2>&1
)

echo [*] Pulling latest OpenWebUI image...
docker pull ghcr.io/open-webui/open-webui:latest

echo [*] Starting OpenWebUI container...
docker run -d ^
  -p 3000:8080 ^
  --add-host=host.docker.internal:host-gateway ^
  -e OLLAMA_BASE_URL=http://host.docker.internal:11434 ^
  --name open-webui ^
  ghcr.io/open-webui/open-webui:latest

if errorlevel 1 (
    echo [ERROR] Failed to start OpenWebUI
    pause
    exit /b 1
)

echo.
echo ========================================
echo OpenWebUI is starting...
echo ========================================
echo.
echo Access URL: http://localhost:3000
echo.
echo The Ollama Base URL is configured to: http://host.docker.internal:11434
echo.
echo Waiting 10 seconds before opening browser...
timeout /t 10 /nobreak

REM Try to open browser
start http://localhost:3000

echo.
echo OpenWebUI is now running in Docker!
echo To stop it, run:
echo   docker stop open-webui
echo.
echo To view logs:
echo   docker logs -f open-webui
echo.

pause
