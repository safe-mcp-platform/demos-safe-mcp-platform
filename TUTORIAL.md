# ⚡ Quick Start - User Experience Testing

**Get started in 5 minutes!**

---

## 🎯 Three Simple Commands to Experience Everything

### Option 1: Developer Journey (See vulnerable → secure)

```bash
cd /Users/saurabh_sharmila_nysa_mac/Desktop/Saurabh_OSS/safe-mcp-platform/user-experience-testing

# See the problem (attacks succeed)
python 1-vulnerable-server/attacks/attack_command_injection.py

# See the solution (attacks blocked)
python 2-secure-server/secure_weather_server.py
```

**Result:** Understand how `@secure()` protects in <5 minutes!

---

### Option 2: User Journey (See platform protection)

```bash
cd /Users/saurabh_sharmila_nysa_mac/Desktop/Saurabh_OSS/safe-mcp-platform

# Start platform
docker-compose up -d

# Open dashboard
open http://localhost:8000

# See detections in real-time
```

**Result:** See gateway protection in action!

---

### Option 3: Complete Demo (Both perspectives)

```bash
cd /Users/saurabh_sharmila_nysa_mac/Desktop/Saurabh_OSS/safe-mcp-platform/user-experience-testing

# Open the demo script
open 5-demonstrations/demo_script.md

# Follow the script (30 minutes)
```

**Result:** Ready to present to anyone!

---

## 📖 Full Guides

**Pick your path:**

- **Developer** → `3-developer-journey/README.md` (30 min)
- **User** → `4-user-journey/README.md` (45 min)
- **Demo** → `5-demonstrations/demo_script.md` (30 min)

---

## ✅ Success Check

Run this to verify everything works:

```bash
cd /Users/saurabh_sharmila_nysa_mac/Desktop/Saurabh_OSS/safe-mcp-platform/user-experience-testing

# Quick test
python -c "
import sys
sys.path.insert(0, '../safe-mcp-sdk')
from safe_mcp_sdk import secure
print('✅ SDK imported successfully!')

import asyncio
from secure_weather_server import get_weather

async def test():
    try:
        await get_weather('london; rm -rf /')
        print('❌ Attack not blocked')
    except Exception as e:
        print('✅ Attack blocked successfully!')
        print(f'   Reason: {str(e)[:100]}')

asyncio.run(test())
"
```

**Expected:** Both checkmarks ✅

---

## 🚨 Troubleshooting

**Import errors?**
```bash
pip install -e /path/to/safe-mcp-platform
cd /path/to/safe-mcp-platform/safe-mcp-sdk && pip install -e .
```

**Docker not working?**
```bash
docker-compose -f ../docker-compose.yml up -d
```

---

**Ready! Pick a command above and start experiencing!** 🚀

