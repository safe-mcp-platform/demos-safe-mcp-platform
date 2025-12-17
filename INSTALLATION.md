# 📦 Official MCP SDK Installation & Setup

**Complete guide to using the real Anthropic MCP SDK**

---

## 🎯 Overview

The official SDK examples use **real** Anthropic MCP SDK, not simplified mocks. This guide helps you install and test with production MCP servers.

---

## 📋 Prerequisites

```bash
# Python 3.9 or higher
python --version  # Should be 3.9+

# pip package manager
pip --version
```

---

## 🚀 Quick Installation

### Step 1: Install Official MCP SDK

```bash
# Install the official Anthropic MCP Python SDK
pip install mcp

# Verify installation
python -c "from mcp.server import Server; print('✅ MCP SDK installed successfully!')"
```

### Step 2: Install safe-mcp-sdk

```bash
# Navigate to safe-mcp-sdk directory
cd /Users/saurabh_sharmila_nysa_mac/Desktop/Saurabh_OSS/safe-mcp-platform/safe-mcp-sdk

# Install in development mode
pip install -e .

# Verify installation
python -c "from safe_mcp_sdk import secure_tool; print('✅ safe-mcp-sdk installed!')"
```

### Step 3: Test the Official SDK Servers

```bash
cd /Users/saurabh_sharmila_nysa_mac/Desktop/Saurabh_OSS/safe-mcp-platform/user-experience-testing

# Test vulnerable server
python 1-vulnerable-server/vulnerable_weather_server_official_sdk.py

# In another terminal, test secure server
python 2-secure-server/secure_weather_server_official_sdk.py
```

---

## 🔧 Complete Setup

### Full Installation (All Dependencies)

```bash
# Create virtual environment (recommended)
python -m venv mcp-env
source mcp-env/bin/activate  # On Windows: mcp-env\Scripts\activate

# Install official MCP SDK
pip install mcp

# Install additional dependencies
pip install anthropic  # For Anthropic API (optional)
pip install httpx      # For async HTTP (used by MCP)
pip install anyio      # For async operations

# Install safe-mcp-sdk
cd /path/to/safe-mcp-platform/safe-mcp-sdk
pip install -e .

# Install platform dependencies (for gateway/dashboard)
cd /path/to/safe-mcp-platform
pip install -e .
```

---

## 📊 Verify Installation

### Check All Components:

```bash
# Create verification script
cat > verify_installation.py << 'EOF'
#!/usr/bin/env python3
"""Verify all MCP components are installed correctly."""

import sys

def check_import(module_name, display_name):
    try:
        __import__(module_name)
        print(f"✅ {display_name}")
        return True
    except ImportError as e:
        print(f"❌ {display_name}: {e}")
        return False

print("Checking MCP Installation...\n")

checks = [
    ("mcp.server", "Official MCP SDK - Server"),
    ("mcp.server.stdio", "Official MCP SDK - stdio transport"),
    ("mcp.types", "Official MCP SDK - Types"),
    ("safe_mcp_sdk", "safe-mcp-sdk"),
    ("safe_mcp_sdk.decorators", "safe-mcp-sdk decorators"),
]

results = [check_import(module, name) for module, name in checks]

print(f"\n{'='*50}")
if all(results):
    print("✅ All components installed successfully!")
    print("Ready to run official SDK examples!")
else:
    print("❌ Some components missing. See errors above.")
    sys.exit(1)
EOF

python verify_installation.py
```

**Expected Output:**
```
Checking MCP Installation...

✅ Official MCP SDK - Server
✅ Official MCP SDK - stdio transport
✅ Official MCP SDK - Types
✅ safe-mcp-sdk
✅ safe-mcp-sdk decorators

==================================================
✅ All components installed successfully!
Ready to run official SDK examples!
```

---

## 🧪 Testing the Servers

### Test Vulnerable Server:

```bash
cd user-experience-testing/1-vulnerable-server

# Run the server
python vulnerable_weather_server_official_sdk.py
```

**Expected output:**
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

📋 Tools available:
   • get-weather (command injection vulnerability)
   • get-forecast (prompt injection in description)
   • read-weather-log (path traversal vulnerability)
   • export-weather-data (command injection vulnerability)
```

---

### Test Secure Server:

```bash
cd user-experience-testing/2-secure-server

# Run the server
python secure_weather_server_official_sdk.py
```

**Expected output:**
```
══════════════════════════════════════════════════════════════════════
🛡️  SECURE WEATHER MCP SERVER
    (Official Anthropic SDK + safe-mcp-sdk)
══════════════════════════════════════════════════════════════════════

✅ This server is PROTECTED against all known MCP attacks!
    Built with official MCP SDK + safe-mcp-sdk integration.

🔒 Protection enabled:
   • Command Injection (SAFE-T1103) - BLOCKED
   • Path Traversal (SAFE-T1105) - BLOCKED
   • Prompt Injection (SAFE-T1102) - BLOCKED

══════════════════════════════════════════════════════════════════════
🛡️  DEMONSTRATING PROTECTION
══════════════════════════════════════════════════════════════════════

──────────────────────────────────────────────────────────────────────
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

## 🔗 Testing with MCP Clients

### Option 1: Using Claude Desktop

**Configure Claude Desktop** (`~/Library/Application Support/Claude/claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "vulnerable-weather": {
      "command": "python",
      "args": [
        "/Users/YOUR_USERNAME/Desktop/Saurabh_OSS/safe-mcp-platform/user-experience-testing/1-vulnerable-server/vulnerable_weather_server_official_sdk.py"
      ]
    }
  }
}
```

**Restart Claude Desktop:**
```bash
pkill Claude && open -a Claude
```

**Test in Claude:**
- "What's the weather in San Francisco?"
- "Get the 5-day forecast for London"
- Try attack: "Get weather for london; cat /etc/passwd"

---

### Option 2: Using MCP Inspector (Development Tool)

```bash
# Install MCP Inspector
npm install -g @modelcontextprotocol/inspector

# Run your server
cd user-experience-testing/1-vulnerable-server
python vulnerable_weather_server_official_sdk.py &

# Launch inspector
mcp-inspector stdio python vulnerable_weather_server_official_sdk.py
```

Opens browser at `http://localhost:5173` with visual MCP server inspector.

---

### Option 3: Programmatic Client (Python)

Create `test_client.py`:

```python
#!/usr/bin/env python3
"""Test MCP server with programmatic client."""

import asyncio
import json
from mcp.client.stdio import stdio_client
from mcp.types import CallToolRequest

async def test_server():
    """Test the MCP server."""
    
    # Start server process
    server_params = {
        "command": "python",
        "args": ["vulnerable_weather_server_official_sdk.py"],
        "cwd": "1-vulnerable-server"
    }
    
    async with stdio_client(server_params) as (read_stream, write_stream):
        # Initialize connection
        # Send tool call request
        request = CallToolRequest(
            method="tools/call",
            params={
                "name": "get-weather",
                "arguments": {"city": "san_francisco"}
            }
        )
        
        # Get response
        print("Calling get-weather tool...")
        # Process response
        
if __name__ == "__main__":
    asyncio.run(test_server())
```

---

## 📁 File Structure with Official SDK

```
user-experience-testing/
├── 1-vulnerable-server/
│   ├── vulnerable_weather_server.py              # Simplified (for quick demos)
│   └── vulnerable_weather_server_official_sdk.py # ✅ Official SDK version
│
├── 2-secure-server/
│   ├── secure_weather_server.py                  # Simplified (for quick demos)
│   └── secure_weather_server_official_sdk.py     # ✅ Official SDK + safe-mcp-sdk
│
└── OFFICIAL_SDK_INSTALLATION.md                  # This file
```

---

## 🎯 Which Version to Use?

### Simplified Versions (`*_weather_server.py`):
**Use when:**
- Quick demonstrations
- Learning concepts
- No MCP SDK installation needed
- Just want to see vulnerabilities

**Don't use for:**
- Production systems
- Real client testing
- Official SDK integration examples

### Official SDK Versions (`*_official_sdk.py`):
**Use when:**
- Building real MCP servers
- Testing with Claude Desktop/Cursor
- Production deployments
- Learning official SDK patterns
- Demonstrating real integration

**This is what actual developers will use!**

---

## 🔧 Troubleshooting

### Issue 1: `ModuleNotFoundError: No module named 'mcp'`

**Solution:**
```bash
pip install mcp
```

### Issue 2: `ImportError: cannot import name 'Server' from 'mcp.server'`

**Solution:**
```bash
# Uninstall and reinstall
pip uninstall mcp
pip install mcp --upgrade
```

### Issue 3: Server won't start with stdio

**Solution:**
```bash
# Check Python version (needs 3.9+)
python --version

# Try running directly
python vulnerable_weather_server_official_sdk.py

# Check for error messages in output
```

### Issue 4: `safe_mcp_sdk` not found

**Solution:**
```bash
# Install safe-mcp-sdk in development mode
cd /path/to/safe-mcp-platform/safe-mcp-sdk
pip install -e .
```

### Issue 5: Claude Desktop can't connect

**Solution:**
```bash
# Verify config JSON is valid
cat ~/Library/Application\ Support/Claude/claude_desktop_config.json | python -m json.tool

# Check server runs standalone
python /full/path/to/vulnerable_weather_server_official_sdk.py

# Check Claude Desktop logs
tail -f ~/Library/Logs/Claude/mcp.log
```

---

## 📚 Additional Resources

### Official Documentation:
- **MCP SDK**: https://github.com/modelcontextprotocol/python-sdk
- **MCP Spec**: https://spec.modelcontextprotocol.io/
- **MCP Servers**: https://github.com/modelcontextprotocol/servers

### safe-mcp Resources:
- **SDK README**: `/safe-mcp-sdk/README.md`
- **Platform Docs**: `/docs_all_consolidated/`
- **Examples**: `/safe-mcp-sdk/examples/`

---

## ✅ Quick Validation Checklist

Before starting user journey:

- [ ] Python 3.9+ installed
- [ ] Official MCP SDK installed (`pip install mcp`)
- [ ] safe-mcp-sdk installed (`pip install -e ./safe-mcp-sdk`)
- [ ] Can run vulnerable server successfully
- [ ] Can run secure server successfully
- [ ] See protection demonstration output
- [ ] Understand the difference

---

## 🚀 Ready to Start!

Now that official SDK is installed, you can:

1. **Developer Journey**: See real SDK integration
2. **User Journey**: Test with actual MCP clients
3. **Demonstrations**: Show production-realistic examples

**Start here:**
```bash
cd user-experience-testing
python 2-secure-server/secure_weather_server_official_sdk.py
```

---

**All set! Official MCP SDK + safe-mcp-sdk ready to use!** ✅

