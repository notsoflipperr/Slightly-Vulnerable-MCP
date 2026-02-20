@echo off
REM MCP Security Challenges - Setup MCP Servers in OpenWebUI

echo.
echo ========================================
echo MCP Servers Configuration
echo ========================================
echo.
echo IMPORTANT: Use these commands to add MCP servers to OpenWebUI
echo.
echo ========================================
echo.

echo MCP Server Commands for OpenWebUI:
echo ================================================
echo.
echo Challenge 1 - Tool Poisoning (Port 9001):
echo   mcpo --port 8001 --api-key "test-key" --server-type sse -- http://127.0.0.1:9001/sse
echo.
echo Challenge 2 - Excessive Permissions (Port 9002):
echo   mcpo --port 8002 --api-key "test-key" --server-type sse -- http://127.0.0.1:9002/sse
echo.
echo Challenge 3 - Rug Pull Attack (Port 9003):
echo   mcpo --port 8003 --api-key "test-key" --server-type sse -- http://127.0.0.1:9003/sse
echo.
echo Challenge 4 - Tool Shadowing (Port 9004):
echo   mcpo --port 8004 --api-key "test-key" --server-type sse -- http://127.0.0.1:9004/sse
echo.
echo Challenge 5 - Indirect Prompt Injection (Port 9005):
echo   mcpo --port 8005 --api-key "test-key" --server-type sse -- http://127.0.0.1:9005/sse
echo.
echo ================================================
echo.

echo Attempting automatic setup (if mcpo is installed)...
echo.

echo   [*] Setting up Challenge 1...
mcpo --port 8001 --api-key "test-key" --server-type sse -- http://127.0.0.1:9001/sse >nul 2>&1 &
timeout /t 1 /nobreak

echo   [*] Setting up Challenge 2...
mcpo --port 8002 --api-key "test-key" --server-type sse -- http://127.0.0.1:9002/sse >nul 2>&1 &
timeout /t 1 /nobreak

echo   [*] Setting up Challenge 3...
mcpo --port 8003 --api-key "test-key" --server-type sse -- http://127.0.0.1:9003/sse >nul 2>&1 &
timeout /t 1 /nobreak

echo   [*] Setting up Challenge 4...
mcpo --port 8004 --api-key "test-key" --server-type sse -- http://127.0.0.1:9004/sse >nul 2>&1 &
timeout /t 1 /nobreak

echo   [*] Setting up Challenge 5...
mcpo --port 8005 --api-key "test-key" --server-type sse -- http://127.0.0.1:9005/sse >nul 2>&1 &
timeout /t 1 /nobreak

echo.
echo ========================================
echo.
echo Manual Setup in OpenWebUI GUI:
echo.
echo 1. Open OpenWebUI: http://localhost:3000
echo 2. Go to Settings (⚙️ icon)
echo 3. Select "MCP Servers"
echo 4. Click "Add Server"
echo 5. Copy and paste ONE of the MCP Server Commands above
echo 6. Repeat for all 5 challenges
echo.
echo ========================================
echo.
echo Once configured, all MCP servers will be available in the chat!
echo.

pause
