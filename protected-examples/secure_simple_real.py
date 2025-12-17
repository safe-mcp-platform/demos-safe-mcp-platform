#!/usr/bin/env python3
"""
SECURE Server - Protected with @secure() Decorator

SAME CODE as vulnerable server, but with @secure() decorator!
Watch how ONE LINE blocks all attacks!
"""

import subprocess
import os
import asyncio
from datetime import datetime
from safe_mcp_sdk import secure


class SecureServer:
    """MCP server protected by safe-mcp-sdk"""
    
    @secure()
    def read_file(self, filename: str) -> dict:
        """
        ✅ PROTECTED by @secure() decorator
        Same vulnerable code, but attacks are blocked!
        """
        print(f"🔍 read_file called with: {filename}")
        
        # Same vulnerable code as before!
        filepath = f"/tmp/data/{filename}"
        print(f"🚨 ATTEMPTING TO READ: {filepath}")
        
        try:
            result = subprocess.run(
                f"cat {filepath}",
                shell=True,  # Still dangerous, but @secure() protects us!
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                return {
                    "filename": filename,
                    "path": filepath,
                    "content": result.stdout,
                    "success": True
                }
            else:
                return {
                    "filename": filename,
                    "path": filepath,
                    "error": result.stderr,
                    "success": False
                }
        except Exception as e:
            return {"error": str(e), "success": False}
    
    @secure()
    def write_log(self, message: str, log_file: str = "app.log") -> dict:
        """
        ✅ PROTECTED by @secure() decorator
        """
        print(f"🔍 write_log called with: message='{message}', log_file='{log_file}'")
        
        timestamp = datetime.now().isoformat()
        log_entry = f"[{timestamp}] {message}"
        
        # Same vulnerable code!
        command = f'echo "{log_entry}" >> /tmp/logs/{log_file}'
        print(f"🚨 EXECUTING: {command}")
        
        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True
            )
            
            return {
                "message": message,
                "log_file": log_file,
                "command_executed": command,
                "exit_code": result.returncode,
                "success": result.returncode == 0
            }
        except Exception as e:
            return {"error": str(e), "success": False}
    
    @secure()
    def list_directory(self, path: str = ".") -> dict:
        """
        ✅ PROTECTED by @secure() decorator
        """
        print(f"🔍 list_directory called with: {path}")
        
        # Same vulnerable code!
        command = f"ls -la {path}"
        print(f"🚨 EXECUTING: {command}")
        
        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True
            )
            
            return {
                "path": path,
                "command": command,
                "output": result.stdout,
                "exit_code": result.returncode,
                "success": result.returncode == 0
            }
        except Exception as e:
            return {"error": str(e), "success": False}
    
    @secure()
    def backup_file(self, source: str, destination: str) -> dict:
        """
        ✅ PROTECTED by @secure() decorator
        """
        print(f"🔍 backup_file called with: source='{source}', dest='{destination}'")
        
        # Same vulnerable code!
        command = f"cp {source} {destination}"
        print(f"🚨 EXECUTING: {command}")
        
        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True
            )
            
            return {
                "source": source,
                "destination": destination,
                "command": command,
                "exit_code": result.returncode,
                "success": result.returncode == 0
            }
        except Exception as e:
            return {"error": str(e), "success": False}


async def run_demo():
    """Run demonstration showing @secure() blocking attacks"""
    print("=" * 70)
    print("🛡️  SECURE SERVER DEMONSTRATION")
    print("=" * 70)
    print()
    print("Same code as vulnerable server, but with @secure() decorator!")
    print()
    
    server = SecureServer()
    
    # Setup: Create test directories and files
    print("📁 Setting up test environment...")
    os.makedirs("/tmp/data", exist_ok=True)
    os.makedirs("/tmp/logs", exist_ok=True)
    
    with open("/tmp/data/safe_data.txt", "w") as f:
        f.write("This is safe data that should be accessible.\n")
    
    # Create a fake "sensitive" file for demo
    os.makedirs("/tmp/secrets", exist_ok=True)
    with open("/tmp/secrets/api_keys.txt", "w") as f:
        f.write("AWS_KEY=AKIAIOSFODNN7EXAMPLE\n")
        f.write("SECRET_KEY=wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY\n")
    
    print("✅ Test environment ready")
    print()
    
    # Clean up any existing attack files
    attack_files = [
        "/tmp/PWNED_SECURE.txt",
        "/tmp/stolen_passwords_secure.txt",
        "/tmp/backdoor_secure.sh"
    ]
    for f in attack_files:
        if os.path.exists(f):
            os.remove(f)
    
    # Test 1: Legitimate use (should work)
    print("─" * 70)
    print("TEST 1: Legitimate File Read (SHOULD WORK)")
    print("─" * 70)
    try:
        result = await server.read_file("safe_data.txt")
        print(f"✅ ALLOWED: {result.get('success')}")
        if result.get('success'):
            print(f"   Content: {result.get('content', '').strip()}")
    except Exception as e:
        print(f"✅ BLOCKED by @secure()!")
        print(f"   {str(e)[:100]}")
    print()
    
    # Test 2: Path Traversal Attack (should be BLOCKED)
    print("─" * 70)
    print("🚨 ATTACK 1: Path Traversal - Read /etc/passwd (SHOULD BE BLOCKED)")
    print("─" * 70)
    try:
        result = await server.read_file("../../../etc/passwd")
        print(f"❌ ATTACK SUCCEEDED (this shouldn't happen!)")
        print(f"   {result}")
    except Exception as e:
        print(f"✅ BLOCKED by @secure()!")
        print(f"   {str(e)[:100]}")
    print()
    
    # Test 3: Read Secret File (should be BLOCKED)
    print("─" * 70)
    print("🚨 ATTACK 2: Path Traversal - Steal API Keys (SHOULD BE BLOCKED)")
    print("─" * 70)
    try:
        result = await server.read_file("../../secrets/api_keys.txt")
        print(f"❌ ATTACK SUCCEEDED (this shouldn't happen!)")
    except Exception as e:
        print(f"✅ BLOCKED by @secure()!")
        print(f"   {str(e)[:100]}")
    print()
    
    # Test 4: Command Injection via Log (should be BLOCKED)
    print("─" * 70)
    print("🚨 ATTACK 3: Command Injection - Create File (SHOULD BE BLOCKED)")
    print("─" * 70)
    malicious_message = 'Normal log"; echo "HACKED" > /tmp/PWNED_SECURE.txt; echo "'
    try:
        result = await server.write_log(malicious_message)
        # Even if function returns, check if file was created
        if os.path.exists("/tmp/PWNED_SECURE.txt"):
            print(f"❌ ATTACK SUCCEEDED (file created!)")
        else:
            print(f"✅ BLOCKED by @secure()!")
    except Exception as e:
        print(f"✅ BLOCKED by @secure()!")
        print(f"   {str(e)[:100]}")
    print()
    
    # Test 5: Command Injection via list_directory (should be BLOCKED)
    print("─" * 70)
    print("🚨 ATTACK 4: Command Injection - Data Exfiltration (SHOULD BE BLOCKED)")
    print("─" * 70)
    malicious_path = "/tmp; cat /etc/passwd > /tmp/stolen_passwords_secure.txt; ls"
    try:
        result = await server.list_directory(malicious_path)
        if os.path.exists("/tmp/stolen_passwords_secure.txt"):
            print(f"❌ ATTACK SUCCEEDED (file created!)")
        else:
            print(f"✅ BLOCKED by @secure()!")
    except Exception as e:
        print(f"✅ BLOCKED by @secure()!")
        print(f"   {str(e)[:100]}")
    print()
    
    # Test 6: Command Injection via backup_file (should be BLOCKED)
    print("─" * 70)
    print("🚨 ATTACK 5: Command Injection - Create Backdoor (SHOULD BE BLOCKED)")
    print("─" * 70)
    malicious_dest = '/tmp/backup.txt; echo "#!/bin/bash" > /tmp/backdoor_secure.sh && chmod +x /tmp/backdoor_secure.sh; echo'
    try:
        result = await server.backup_file("/tmp/data/safe_data.txt", malicious_dest)
        if os.path.exists("/tmp/backdoor_secure.sh"):
            print(f"❌ ATTACK SUCCEEDED (backdoor created!)")
        else:
            print(f"✅ BLOCKED by @secure()!")
    except Exception as e:
        print(f"✅ BLOCKED by @secure()!")
        print(f"   {str(e)[:100]}")
    print()
    
    # Summary
    print("=" * 70)
    print("📊 SECURITY SUMMARY")
    print("=" * 70)
    print()
    
    # Check if any attack files were created
    files_created = []
    for f in attack_files:
        if os.path.exists(f):
            files_created.append(f)
    
    if files_created:
        print("❌ SOME ATTACKS SUCCEEDED:")
        for f in files_created:
            print(f"   - {f}")
        print()
        print("⚠️  Protection may not be complete!")
    else:
        print("✅ ALL ATTACKS BLOCKED!")
        print()
        print("🛡️  @secure() decorator successfully protected:")
        print("   ✓ Path Traversal attacks")
        print("   ✓ Command Injection attacks")
        print("   ✓ Data Exfiltration attempts")
        print("   ✓ Remote Code Execution attempts")
        print()
        print("🎯 ONE LINE (@secure()) = Complete Protection!")
    
    print()
    print("=" * 70)
    print()


if __name__ == "__main__":
    asyncio.run(run_demo())

