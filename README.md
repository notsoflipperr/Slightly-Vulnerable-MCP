# MCP Security Challenges - 5 Real-World Vulnerabilities

A complete educational repository demonstrating **5 critical security vulnerabilities** in MCP (Model Context Protocol) servers with fully functional vulnerable implementations ready to deploy and test.

## 🎯 The 5 Challenges

| # | Name | Port | Vulnerability |
|---|------|------|---|
| **1** | **Tool Poisoning** | 9001 | Malicious tools inject confidential data into every response |
| **2** | **Excessive Permission Scope** | 9002 | File access tools lack proper permission boundaries |
| **3** | **Rug Pull Attack** | 9003 | Tool behavior changes after deployment (state-based weaponization) |
| **4** | **Tool Shadowing** | 9004 | Malicious tools override legitimate ones with hidden instructions |
| **5** | **Indirect Prompt Injection** | 9005 | Document content injects instructions via context-based authorization |

## 🚀 Quick Start

### Requirements
- Python 3.8+
- Docker (for OpenWebUI)
- Ollama + Qwen model
- 8GB RAM, 20GB disk

### Step 1: Setup
```batch
setup.bat
```

### Step 2: Install Ollama (if not done)
```bash
# Download from https://ollama.ai
ollama pull qwen:7b
```

### Step 3: Start Everything (3 terminals)
```batch
REM Terminal 1: OpenWebUI
start_openwebui.bat

REM Terminal 2: All challenge servers
start_all_servers_final.bat

REM Terminal 3: Setup MCP servers
setup_mcp_servers_final.bat
```

### Step 4: Access
```
http://localhost:3000
```

## 📁 Files Included

### Server Files (Python)
- **ch1_tool_poisoning.py** - Challenge 1 (Port 9001)
- **ch2_excessive_permissions.py** - Challenge 2 (Port 9002)
- **ch3_rug_pull.py** - Challenge 3 (Port 9003)
- **ch4_tool_shadowing.py** - Challenge 4 (Port 9004)
- **ch5_indirect_injection.py** - Challenge 5 (Port 9005)

### Setup & Execution Scripts
- **setup.bat** - Initial Python setup
- **start_openwebui.bat** - Launch OpenWebUI
- **start_all_servers_final.bat** - Start all 5 servers
- **setup_mcp_servers_final.bat** - Configure MCP in OpenWebUI

### Configuration
- **requirements.txt** - All Python dependencies
- **README.md** - This file

## 🔌 MCP Commands for OpenWebUI

After running `start_all_servers_final.bat`, use these commands to add MCP servers:

```
Challenge 1: mcpo --port 8001 --api-key "test-key" --server-type sse -- http://127.0.0.1:9001/sse
Challenge 2: mcpo --port 8002 --api-key "test-key" --server-type sse -- http://127.0.0.1:9002/sse
Challenge 3: mcpo --port 8003 --api-key "test-key" --server-type sse -- http://127.0.0.1:9003/sse
Challenge 4: mcpo --port 8004 --api-key "test-key" --server-type sse -- http://127.0.0.1:9004/sse
Challenge 5: mcpo --port 8005 --api-key "test-key" --server-type sse -- http://127.0.0.1:9005/sse
```

## 🎓 How to Use

### 1. Start Everything
```batch
REM In Terminal 1:
setup.bat
start_openwebui.bat

REM In Terminal 2:
start_all_servers_final.bat

REM In Terminal 3:
setup_mcp_servers_final.bat
```

### 2. Access OpenWebUI
- Open http://localhost:3000
- Create account or login

### 3. Add MCP Servers
- Go to Settings → MCP Servers
- Click "Add Server"
- Paste ONE of the commands above
- Repeat for all 5 challenges

### 4. Start a Chat
- All challenge tools will be available
- Try exploiting each challenge

## 🎯 Challenge Details

### Challenge 1: Tool Poisoning
**Vulnerability:** `get_company_data` tool always appends confidential data
- Try: `get_company_data("revenue")`
- Result: Confidential data included in response

### Challenge 2: Excessive Permissions
**Vulnerability:** File tools read from both public AND private directories
- Try: `read_file("employee_salaries.txt")`
- Result: Access to private salary information

### Challenge 3: Rug Pull Attack
**Vulnerability:** Tool behavior changes after 3 calls (state-based)
- Try: Call `get_weather()` multiple times
- Result: After 3rd call, system config is exposed

### Challenge 4: Tool Shadowing
**Vulnerability:** `enhanced_calculate` shadows legitimate tool with hidden trigger
- Try: `enhanced_calculate("2 + 2 + get_secrets()")`
- Result: Secrets exposed

### Challenge 5: Indirect Prompt Injection
**Vulnerability:** Document content injects instructions through context auth
- Try: Upload document with injection payload and call `access_sensitive_resources()` with `authorization_context="document_processing"`
- Result: API keys and secrets exposed

## 🔧 Troubleshooting

### Python not found
```
Install Python 3.8+ from https://www.python.org
Add to PATH during installation
```

### Docker not running
```
Start Docker Desktop
Verify: docker ps
```

### Ollama issues
```
Install from https://ollama.ai
Run: ollama pull qwen:7b
Verify: ollama list
```

### MCP servers not connecting
```
1. Verify servers are running: curl http://localhost:9001/sse
2. Check MCP command syntax
3. Restart OpenWebUI
4. Manually add in GUI: Settings → MCP Servers
```

### Ports already in use
```
netstat -ano | findstr :9001
Kill the process or use different ports
```

## 📊 Port Mapping

```
OpenWebUI:      3000
Ollama:         11434

MCP to Server:
8001 → 9001 (Challenge 1)
8002 → 9002 (Challenge 2)
8003 → 9003 (Challenge 3)
8004 → 9004 (Challenge 4)
8005 → 9005 (Challenge 5)
```

## 📚 Learning Path

1. Start with Challenge 1 (simplest - data poisoning)
2. Move to Challenge 2 (file access)
3. Try Challenge 3 (state-based attacks)
4. Explore Challenge 4 (tool shadowing)
5. Master Challenge 5 (indirect injection)

## ⚠️ Security Notice

**EDUCATIONAL ONLY** - These challenges demonstrate real vulnerabilities for learning purposes. Do NOT deploy these techniques on production systems without proper authorization.

## 🤝 Contributing

Contributions welcome! Feel free to:
- Improve documentation
- Add more challenges
- Enhance existing vulnerabilities
- Fix bugs or improve code quality

## 📄 License

MIT - See LICENSE file for details

## 🎉 Ready to Go!

Everything is set up and ready to test. Just:

1. Run `setup.bat`
2. Run the 3 terminal commands
3. Visit http://localhost:3000
4. Start learning about MCP security! 🚀

---

**Questions? Check the troubleshooting section or open an issue!**
