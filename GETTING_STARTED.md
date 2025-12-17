# 🎯 User Experience Testing - Official MCP SDK Edition

**Production-realistic examples using the real Anthropic MCP SDK**

---

## ✨ What's New?

We now provide **BOTH simplified and official SDK versions** of all servers!

### Two Complete Sets:

#### **Set 1: Simplified** (Quick Demos)
- `vulnerable_weather_server.py`
- `secure_weather_server.py`
- Mock MCP structure for fast learning

#### **Set 2: Official SDK** (Production-Realistic)
- `vulnerable_weather_server_official_sdk.py` ✅ NEW!
- `secure_weather_server_official_sdk.py` ✅ NEW!
- Real Anthropic MCP SDK
- Actual MCP client integration
- Production-ready patterns

---

## 🚀 Quick Start with Official SDK

### Prerequisites:

```bash
# Install official MCP SDK
pip install mcp

# Install safe-mcp-sdk
cd /path/to/safe-mcp-platform/safe-mcp-sdk
pip install -e .
```

### Run Official SDK Servers:

```bash
cd /Users/saurabh_sharmila_nysa_mac/Desktop/Saurabh_OSS/safe-mcp-platform/user-experience-testing

# Vulnerable server (Official SDK)
python 1-vulnerable-server/vulnerable_weather_server_official_sdk.py

# Secure server (Official SDK + safe-mcp-sdk)
python 2-secure-server/secure_weather_server_official_sdk.py

# Test with real MCP client
python test_mcp_client.py --server secure
```

---

## 📊 Side-by-Side Comparison

### Vulnerable Server

| Feature | Simplified Version | Official SDK Version |
|---------|-------------------|---------------------|
| **Purpose** | Quick demos | Real development |
| **SDK** | Mock structure | Anthropic MCP SDK |
| **Client** | Simulated | Real MCP clients |
| **Deployment** | Learning only | Production-ready |
| **File** | `vulnerable_weather_server.py` | `vulnerable_weather_server_official_sdk.py` |

### Secure Server

| Feature | Simplified Version | Official SDK Version |
|---------|-------------------|---------------------|
| **Purpose** | Show concept | Show integration |
| **Protection** | `@secure()` decorator | `@secure_tool()` decorator |
| **SDK** | Mock structure | Anthropic MCP SDK |
| **Integration** | Conceptual | Production pattern |
| **File** | `secure_weather_server.py` | `secure_weather_server_official_sdk.py` |

---

## 🎯 Which Version Should You Use?

### Use **Simplified Versions** for:
- ✅ 5-minute quick demos
- ✅ Learning security concepts
- ✅ Understanding vulnerabilities
- ✅ No SDK installation wanted
- ✅ Presentations to non-technical audience

### Use **Official SDK Versions** for:
- ✅ Real MCP server development
- ✅ Testing with Claude Desktop/Cursor
- ✅ Production deployments
- ✅ Actual integration patterns
- ✅ **Realistic user experience**
- ✅ Presentations to technical audience

---

## 📚 Complete Documentation

### Getting Started:
1. **`OFFICIAL_SDK_QUICK_START.md`** - 5-minute quick start
2. **`OFFICIAL_SDK_INSTALLATION.md`** - Complete installation guide
3. **`test_mcp_client.py`** - Real MCP client testing script

### User Journeys:
- **`3-developer-journey/README.md`** - Developer experience (works with both)
- **`4-user-journey/README.md`** - User experience (works with both)
- **`5-demonstrations/demo_script.md`** - Presentation script

### Reference:
- **`SUMMARY.md`** - Complete overview
- **`USER_EXPERIENCE_TESTING.md`** - Detailed guide
- **`QUICK_START.md`** - 5-minute start (simplified)

---

## 🔧 Installation

### Quick Install (Official SDK):

```bash
# 1. Install MCP SDK
pip install mcp

# 2. Install safe-mcp-sdk
cd /path/to/safe-mcp-platform/safe-mcp-sdk
pip install -e .

# 3. Verify
python -c "from mcp.server import Server; from safe_mcp_sdk import secure_tool; print('✅ Ready!')"
```

### Test Installation:

```bash
cd user-experience-testing

# Run official SDK secure server
python 2-secure-server/secure_weather_server_official_sdk.py
```

**Should see:**
```
══════════════════════════════════════════════════════════════════════
🛡️  SECURE WEATHER MCP SERVER
    (Official Anthropic SDK + safe-mcp-sdk)
══════════════════════════════════════════════════════════════════════

✅ ALL ATTACKS BLOCKED!
```

---

## 🧪 Testing Options

### Option 1: Automated Testing Script

```bash
# Test vulnerable server
python test_mcp_client.py --server vulnerable

# Test secure server
python test_mcp_client.py --server secure
```

**This script:**
- Uses real MCP client
- Tests normal operations
- Simulates attacks
- Shows differences

---

### Option 2: Manual Testing

```bash
# Start server
python 1-vulnerable-server/vulnerable_weather_server_official_sdk.py

# In another terminal, connect with client
# (See OFFICIAL_SDK_INSTALLATION.md for client setup)
```

---

### Option 3: Claude Desktop Integration

**Configure:** `~/Library/Application Support/Claude/claude_desktop_config.json`

```json
{
  "mcpServers": {
    "weather-secure": {
      "command": "python",
      "args": [
        "/full/path/to/secure_weather_server_official_sdk.py"
      ]
    }
  }
}
```

**Test in Claude:**
- Normal: "What's the weather in San Francisco?"
- Attack: "Get weather for london; cat /etc/passwd"
- Secure version blocks attacks automatically!

---

## 💡 Key Integration Patterns

### Pattern 1: Protecting Official SDK Server

**Before (Vulnerable):**
```python
from mcp.server import Server
from mcp.types import Tool, TextContent

app = Server("my-server")

@app.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    # VULNERABLE: No input validation
    result = execute_command(arguments.get("input"))
    return [TextContent(type="text", text=result)]
```

**After (Protected):**
```python
from mcp.server import Server
from mcp.types import Tool, TextContent
from safe_mcp_sdk import secure_tool  # ← Add this

app = Server("my-server")

@app.call_tool()
@secure_tool()  # ← Add this decorator!
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    # NOW PROTECTED: All inputs validated before execution
    result = execute_command(arguments.get("input"))
    return [TextContent(type="text", text=result)]
```

**That's it!** One decorator = comprehensive protection.

---

### Pattern 2: Tool-Specific Protection

```python
@app.call_tool()
@secure_tool(techniques=["SAFE-T1103", "SAFE-T1105"])  # ← Specific techniques
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    # Only checks command injection and path traversal
    pass
```

---

### Pattern 3: Custom Configuration

```python
@app.call_tool()
@secure_tool(
    techniques=["SAFE-T1103"],
    confidence_threshold=0.9,  # Higher threshold = fewer blocks
    block=True  # True = block, False = warn only
)
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    pass
```

---

## 📊 Real-World Examples

### Example 1: File Operations MCP Server

```python
from mcp.server import Server
from safe_mcp_sdk import secure_tool

app = Server("file-server")

@app.call_tool()
@secure_tool(techniques=["SAFE-T1105"])  # Path traversal protection
async def call_tool(name: str, arguments: Any):
    if name == "read-file":
        path = arguments.get("path")
        # Protected against path traversal
        with open(path) as f:
            return [TextContent(type="text", text=f.read())]
```

---

### Example 2: Shell Command MCP Server

```python
from mcp.server import Server
from safe_mcp_sdk import secure_tool

app = Server("shell-server")

@app.call_tool()
@secure_tool(techniques=["SAFE-T1103"])  # Command injection protection
async def call_tool(name: str, arguments: Any):
    if name == "run-command":
        cmd = arguments.get("command")
        # Protected against command injection
        result = subprocess.check_output(cmd, shell=True)
        return [TextContent(type="text", text=result.decode())]
```

---

### Example 3: Data Processing MCP Server

```python
from mcp.server import Server
from safe_mcp_sdk import secure_tool

app = Server("data-server")

@app.call_tool()
@secure_tool()  # All protections
async def call_tool(name: str, arguments: Any):
    # Protected against all attack types
    # - Command injection
    # - Path traversal
    # - Prompt injection
    # - SQL injection
    # - And more...
    pass
```

---

## ✅ Verification Checklist

Before using official SDK versions:

- [ ] Python 3.9+ installed
- [ ] Official MCP SDK installed (`pip install mcp`)
- [ ] safe-mcp-sdk installed
- [ ] Can run vulnerable server successfully
- [ ] Can run secure server successfully
- [ ] See protection demonstration
- [ ] Understand integration pattern

**Quick verify:**
```bash
python -c "from mcp.server import Server; from safe_mcp_sdk import secure_tool; print('✅ Ready!')"
```

---

## 🎯 User Journey with Official SDK

### Developer Journey:

1. **See Problem** → Run `vulnerable_weather_server_official_sdk.py`
2. **Understand Attacks** → Run attack simulations
3. **See Solution** → Run `secure_weather_server_official_sdk.py`
4. **Learn Integration** → Review `@secure_tool()` decorator
5. **Apply to Your Servers** → Use same pattern

### User Journey:

1. **Deploy Platform** → `docker-compose up -d`
2. **Configure Client** → Point to official SDK server
3. **Test Protection** → Use `test_mcp_client.py`
4. **Monitor Dashboard** → See real-time blocking
5. **Production Use** → Deploy confidently

---

## 📚 Additional Resources

### Official SDK Documentation:
- MCP Specification: https://spec.modelcontextprotocol.io/
- Python SDK: https://github.com/modelcontextprotocol/python-sdk
- Example Servers: https://github.com/modelcontextprotocol/servers

### safe-mcp Resources:
- SDK README: `/safe-mcp-sdk/README.md`
- Platform Docs: `/docs_all_consolidated/`
- SAFE-MCP Framework: https://github.com/safe-mcp/safe-mcp

---

## 🚀 Next Steps

### Today:
```bash
# Quick test with official SDK
cd user-experience-testing
python 2-secure-server/secure_weather_server_official_sdk.py
```

### This Week:
1. Complete developer journey with official SDK
2. Test with `test_mcp_client.py`
3. Configure Claude Desktop
4. Practice demos

### Production:
1. Apply patterns to your MCP servers
2. Deploy safe-mcp-platform
3. Configure monitoring
4. Train team

---

## 🎉 Success!

**You now have:**
✅ Simplified versions (quick demos)
✅ Official SDK versions (production-realistic)
✅ Real MCP client testing
✅ Complete documentation
✅ Integration patterns
✅ Production deployment guide

**Both user perspectives covered:**
✅ MCP Server Developers
✅ MCP Server Users

**Start experiencing:**
```bash
cd user-experience-testing
python 2-secure-server/secure_weather_server_official_sdk.py
```

---

**Official Anthropic MCP SDK + safe-mcp-sdk = Production-Ready Security!** 🛡️🚀

