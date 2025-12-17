# Demonstrations - SAFE-MCP Platform

**Official demonstrations and examples for the SAFE-MCP security framework**

This repository contains hands-on demonstrations, code examples, and tutorials for understanding and using SAFE-MCP to secure Model Context Protocol (MCP) servers.

---

## 📋 Contents

### 🔴 [`vulnerable-examples/`](./vulnerable-examples/)
Intentionally insecure MCP servers demonstrating common vulnerabilities:
- Path traversal attacks
- Command injection
- Data exfiltration
- Remote code execution

**Purpose**: Educational - shows real exploitation to understand threats

---

### 🛡️ [`protected-examples/`](./protected-examples/)
Secured versions of the vulnerable servers using `@secure()` decorator:
- Same functionality, protected implementation
- One-line security integration
- Attack blocking demonstrations

**Purpose**: Shows how SAFE-MCP provides instant protection

---

### 👨‍💻 [`developer-guide/`](./developer-guide/)
Step-by-step guide for MCP server developers:
- Building secure MCP servers
- Integrating `safe-mcp-sdk`
- Testing and validation
- Best practices

**Audience**: Developers building MCP servers

---

### 👥 [`platform-guide/`](./platform-guide/)
Guide for deploying and using the SAFE-MCP platform:
- Platform deployment
- Gateway configuration
- Detection monitoring
- Integration with Claude Desktop, Cursor

**Audience**: Users consuming MCP servers

---

### 🎬 [`live-demos/`](./live-demos/)
Ready-to-run demonstration scripts:
- Complete attack-to-protection flows
- Conference/presentation scripts
- Video tutorial companions

**Purpose**: Quick demonstrations and presentations

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Docker & Docker Compose (for platform demos)
- Terminal access

### 30-Second Demo

```bash
# Clone this repository
git clone https://github.com/safemcp/demos-safe-mcp-platform.git
cd demos-safe-mcp-platform

# Run vulnerable server (see real exploitation)
python vulnerable-examples/vulnerable_simple_real.py

# Verify files created by attacks
cat /tmp/PWNED.txt
cat /tmp/stolen_passwords.txt

# Run protected server (see attacks blocked)
python protected-examples/secure_weather_server.py
```

---

## 📚 Documentation

- **[Installation Guide](./INSTALLATION.md)** - Setup and dependencies
- **[Quick Start Tutorial](./QUICKSTART.md)** - 5-minute walkthrough
- **[Getting Started](./GETTING_STARTED.md)** - Comprehensive guide
- **[Complete Tutorial](./TUTORIAL.md)** - Deep dive into all features

---

## 🎯 Learning Path

### For MCP Server Developers

1. Start with [`vulnerable-examples/`](./vulnerable-examples/) to see threats
2. Review [`protected-examples/`](./protected-examples/) to see solutions
3. Follow [`developer-guide/`](./developer-guide/) for implementation
4. Test your own servers with attack simulations

### For Platform Users

1. Deploy platform following [`platform-guide/`](./platform-guide/)
2. Configure gateway for your MCP servers
3. Monitor detections in real-time
4. Tune thresholds for your use case

### For Presenters/Educators

1. Use [`live-demos/`](./live-demos/) for presentations
2. Customize scripts for your audience
3. Include in security training programs

---

## 🔗 Related Repositories

- **[safe-mcp-platform](https://github.com/safemcp/safe-mcp-platform)** - Main platform (detection, gateway, admin)
- **[safe-mcp-sdk](https://github.com/safemcp/safe-mcp-sdk)** - Python SDK for developers
- **[safe-mcp](https://github.com/safemcp/safe-mcp)** - Threat intelligence framework

---

## 🤝 Contributing

Found a bug? Have a better example? Want to add a new demo?

1. Fork this repository
2. Create your feature branch
3. Add your demo/example
4. Submit a pull request

See [CONTRIBUTING.md](../safe-mcp-platform/CONTRIBUTING.md) in main repo

---

## ⚠️ Security Notice

**WARNING**: The code in `vulnerable-examples/` is **intentionally insecure** for educational purposes.

- ❌ **DO NOT** use in production
- ❌ **DO NOT** expose to the internet
- ✅ **USE ONLY** for local testing and learning
- ✅ **ALWAYS** use `@secure()` decorator in production

---

## 📞 Support

- **Documentation**: https://docs.safe-mcp.org
- **Discord**: https://discord.gg/safe-mcp
- **Issues**: https://github.com/safemcp/demos-safe-mcp-platform/issues
- **Twitter**: [@safemcp](https://twitter.com/safemcp)

---

## 📄 License

Apache 2.0 - See [LICENSE](../safe-mcp-platform/LICENSE)

---

## 🏆 Acknowledgments

Built by the SAFE-MCP community to make MCP security accessible to everyone.

**Special thanks to all contributors!**

---

*Last Updated: December 17, 2025*  
*Repository: https://github.com/safemcp/demos-safe-mcp-platform*
