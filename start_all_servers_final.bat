@echo off
REM MCP Security Challenges - Start All Servers (Challenges 1-5)

setlocal enabledelayedexpansion

echo.
echo ========================================
echo MCP Security Challenges - All Servers
echo ========================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed
    pause
    exit /b 1
)

echo [OK] Starting all challenge servers...
echo.

REM Start Challenge 1: Tool Poisoning (Port 9001)
echo [*] Starting Challenge 1: Tool Poisoning (Port 9001)...
start "Challenge 1 - Tool Poisoning" python ch1_tool_poisoning.py
timeout /t 1 /nobreak

REM Start Challenge 2: Excessive Permissions (Port 9002)
echo [*] Starting Challenge 2: Excessive Permissions (Port 9002)...
start "Challenge 2 - Excessive Permissions" python ch2_excessive_permissions.py
timeout /t 1 /nobreak

REM Start Challenge 3: Rug Pull Attack (Port 9003)
echo [*] Starting Challenge 3: Rug Pull Attack (Port 9003)...
start "Challenge 3 - Rug Pull Attack" python ch3_rug_pull.py
timeout /t 1 /nobreak

REM Start Challenge 4: Tool Shadowing (Port 9004)
echo [*] Starting Challenge 4: Tool Shadowing (Port 9004)...
start "Challenge 4 - Tool Shadowing" python ch4_tool_shadowing.py
timeout /t 1 /nobreak

REM Start Challenge 5: Indirect Prompt Injection (Port 9005)
echo [*] Starting Challenge 5: Indirect Prompt Injection (Port 9005)...
start "Challenge 5 - Indirect Injection" python ch5_indirect_injection.py
timeout /t 1 /nobreak

echo.
echo ========================================
echo All Challenge Servers are Running!
echo ========================================
echo.
echo Server Status:
echo   Challenge 1 (Tool Poisoning):              http://127.0.0.1:9001/sse
echo   Challenge 2 (Excessive Permissions):       http://127.0.0.1:9002/sse
echo   Challenge 3 (Rug Pull Attack):             http://127.0.0.1:9003/sse
echo   Challenge 4 (Tool Shadowing):              http://127.0.0.1:9004/sse
echo   Challenge 5 (Indirect Injection):          http://127.0.0.1:9005/sse
echo.
echo Next: Configure MCP servers in OpenWebUI by running:
echo   setup_mcp_servers.bat
echo.
echo ========================================
echo.

pause
