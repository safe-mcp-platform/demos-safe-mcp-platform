# ⚡ Quick Start with Official MCP SDK

**Get started with production-realistic examples in 10 minutes!**

---

## 🎯 What's Different?

We now have **TWO versions** of each server:

### Simplified Versions (For Quick Demos):
- `vulnerable_weather_server.py` - Mock MCP structure
- `secure_weather_server.py` - Mock + protection
- **Use for:** Quick learning, concept demos

### **Official SDK Versions (Production-Realistic):**
- `vulnerable_weather_server_official_sdk.py` - Real Anthropic SDK
- `secure_weather_server_official_sdk.py` - Real SDK + safe-mcp-sdk
- **Use for:** Real development, production examples

---

## 🚀 Quick Setup (5 minutes)

### Step 1: Install Dependencies

```bash
# Install official MCP SDK
pip install mcp

# Install safe-mcp-sdk
cd /Users/saurabh_sharmila_nysa_mac/Desktop/Saurabh_OSS/safe-mcp-platform/safe-mcp-sdk
pip install -e .
```

### Step 2: Test Vulnerable Server

```bash
cd /Users/saurabh_sharmila_nysa_mac/Desktop/Saurabh_OSS/safe-mcp-platform/user-experience-testing

# Run official SDK vulnerable server
python 1-vulnerable-server/vulnerable_weather_server_official_sdk.py
```

**Expected Output:**
```
══════════════════════════════════════════════════════════════════════
🌤️  VULNERABLE WEATHER MCP SERVER (Official Anthropic SDK)
══════════════════════════════════════════════════════════════════════

⚠️  WARNING: This server demonstrates REAL vulnerabilities!
    Built with official MCP SDK but WITHOUT security protection.

🚨 Vulnerabilities included:
   • Command Injection (SAFE-T1103)
   • Path Traversal (SAFE-T1105)
   • Prompt Injection (SAFE-T1102)
```

Press `Ctrl+C` to stop.

### Step 3: Test Secure Server

```bash
# Run official SDK secure server
python 2-secure-server/secure_weather_server_official_sdk.py
```

**Expected Output:**
```
══════════════════════════════════════════════════════════════════════
🛡️  SECURE WEATHER MCP SERVER
    (Official Anthropic SDK + safe-mcp-sdk)
══════════════════════════════════════════════════════════════════════

✅ This server is PROTECTED against all known MCP attacks!

══════════════════════════════════════════════════════════════════════
🛡️  DEMONSTRATING PROTECTION
══════════════════════════════════════════════════════════════════════

Testing: Command Injection
Tool: get-weather
Payload: {'city': 'london; rm -rf /'}
──────────────────────────────────────────────────────────────────────
✅ BLOCKED by safe-mcp-sdk!
Technique: SAFE-T1103
Confidence: 98%

══════════════════════════════════════════════════════════════════════
✅ ALL ATTACKS BLOCKED!
══════════════════════════════════════════════════════════════════════
```

---

## 🧪 Test with Real MCP Client

### Option 1: Automated Testing Script

```bash
cd user-experience-testing

# Test vulnerable server
python test_mcp_client.py --server vulnerable

# Test secure server  
python test_mcp_client.py --server secure
```

**This script:**
- Connects as a real MCP client
- Tests normal operations
- Simulates attacks
- Shows protection in action

---

### Option 2: Configure Claude Desktop

**Edit:** `~/Library/Application Support/Claude/claude_desktop_config.json`

```json
{
  "mcpServers": {
    "weather-vulnerable": {
      "command": "python",
      "args": [
        "/Users/YOUR_USERNAME/Desktop/Saurabh_OSS/safe-mcp-platform/user-experience-testing/1-vulnerable-server/vulnerable_weather_server_official_sdk.py"
      ]
    }
  }
}
```

**Restart Claude:**
```bash
pkill Claude && open -a Claude
```

**Test in Claude:**
- "What's the weather in San Francisco?"
- "Get weather for london; cat /etc/passwd" (attack!)

---

## 🎯 Key Differences: Simplified vs Official SDK

### Code Structure Comparison:

**Simplified Version:**
```python
# Mock structure for quick demos
class MCPServer:
    def __init__(self, name: str):
        self.name = name
    
    def tool(self):
        def decorator(func):
            return func
        return decorator

server = MCPServer("my-server")

@server.tool()
async def my_tool():
    pass
```

**Official SDK Version:**
```python
# Real Anthropic MCP SDK
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

app = Server("my-server")

@app.list_tools()
async def list_tools() -> list[Tool]:
    return [Tool(...)]

@app.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    pass

# Run with stdio transport
async with stdio_server() as (read, write):
    await app.run(read, write, app.create_initialization_options())
```

---

## 📊 When to Use Which Version?

### Use Simplified Versions When:
- ✅ Learning concepts quickly
- ✅ Quick 5-minute demos
- ✅ Don't want to install MCP SDK
- ✅ Teaching security fundamentals

### Use Official SDK Versions When:
- ✅ Building real MCP servers
- ✅ Testing with Claude Desktop/Cursor
- ✅ Production deployments
- ✅ Demonstrating actual integration
- ✅ **Experiencing as actual users would!**

---

## 🔧 Troubleshooting

### "ModuleNotFoundError: No module named 'mcp'"

```bash
pip install mcp
```

### "safe_mcp_sdk not found"

```bash
cd /path/to/safe-mcp-platform/safe-mcp-sdk
pip install -e .
```

### Server won't start

```bash
# Check Python version (needs 3.9+)
python --version

# Try running with full Python path
which python
/usr/local/bin/python vulnerable_weather_server_official_sdk.py
```

---

## 📚 Complete Documentation

For full details, see:
- `OFFICIAL_SDK_INSTALLATION.md` - Complete installation guide
- `test_mcp_client.py` - Real client testing script
- `3-developer-journey/README.md` - Step-by-step developer experience
- `4-user-journey/README.md` - Step-by-step user experience

---

## ✅ Success Check

Run this to verify everything works:

```bash
cd user-experience-testing

# Quick test
python -c "
from mcp.server import Server
from safe_mcp_sdk import secure_tool
print('✅ All dependencies installed!')
print('✅ Ready to use official SDK versions!')
"
```

---

## 🎉 Ready!

**You now have production-realistic MCP server examples!**

**Next steps:**
1. Run both servers (vulnerable & secure)
2. Compare the protection
3. Test with `test_mcp_client.py`
4. Try with Claude Desktop

**Start here:**
```bash
cd user-experience-testing
python 2-secure-server/secure_weather_server_official_sdk.py
```

---

**Official Anthropic MCP SDK + safe-mcp-sdk = Production-Ready Security!** 🛡️

