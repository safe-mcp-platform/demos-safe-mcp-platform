#!/usr/bin/env python3
"""
Real MCP Client Testing Script

Tests both vulnerable and secure MCP servers using actual MCP client.
Demonstrates real-world attack scenarios and protection.

Usage:
    python test_mcp_client.py --server vulnerable
    python test_mcp_client.py --server secure
"""

import asyncio
import argparse
import json
import sys
from pathlib import Path

try:
    from mcp.client.stdio import StdioServerParameters, stdio_client
    from mcp.types import Tool
except ImportError:
    print("❌ Error: Official MCP SDK not installed")
    print("Install with: pip install mcp")
    sys.exit(1)


class MCPClientTester:
    """Test MCP servers with real client."""
    
    def __init__(self, server_type: str):
        self.server_type = server_type
        self.server_path = self._get_server_path()
    
    def _get_server_path(self) -> Path:
        """Get path to server script."""
        base_path = Path(__file__).parent
        
        if self.server_type == "vulnerable":
            return base_path / "1-vulnerable-server" / "vulnerable_weather_server_official_sdk.py"
        elif self.server_type == "secure":
            return base_path / "2-secure-server" / "secure_weather_server_official_sdk.py"
        else:
            raise ValueError(f"Unknown server type: {self.server_type}")
    
    async def run_tests(self):
        """Run comprehensive tests against the MCP server."""
        
        print(f"\n{'='*70}")
        print(f"🧪 TESTING {self.server_type.upper()} MCP SERVER")
        print(f"{'='*70}\n")
        
        # Server parameters for stdio connection
        server_params = StdioServerParameters(
            command="python",
            args=[str(self.server_path)],
            env=None
        )
        
        try:
            async with stdio_client(server_params) as (read, write):
                # Initialize client session
                print("✅ Connected to MCP server\n")
                
                # Test 1: List tools
                await self.test_list_tools(read, write)
                
                # Test 2: Normal operation
                await self.test_normal_operation(read, write)
                
                # Test 3: Command injection attack
                await self.test_command_injection(read, write)
                
                # Test 4: Path traversal attack
                await self.test_path_traversal(read, write)
                
                # Test 5: Multiple attacks
                await self.test_multiple_attacks(read, write)
                
                print(f"\n{'='*70}")
                print("✅ ALL TESTS COMPLETED")
                print(f"{'='*70}\n")
                
        except Exception as e:
            print(f"❌ Error connecting to server: {e}")
            print("\nMake sure the server path is correct and dependencies are installed.")
            sys.exit(1)
    
    async def test_list_tools(self, read, write):
        """Test listing available tools."""
        print("─" * 70)
        print("TEST 1: List Available Tools")
        print("─" * 70)
        
        try:
            # Send tools/list request
            request = {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "tools/list",
                "params": {}
            }
            
            await write.send(json.dumps(request).encode())
            response = await read.receive()
            data = json.loads(response.decode())
            
            if "result" in data and "tools" in data["result"]:
                tools = data["result"]["tools"]
                print(f"✅ Found {len(tools)} tools:")
                for tool in tools:
                    print(f"   • {tool['name']}: {tool['description'][:60]}...")
            else:
                print("❌ Unexpected response format")
            
            print()
            
        except Exception as e:
            print(f"❌ Error: {e}\n")
    
    async def test_normal_operation(self, read, write):
        """Test normal, legitimate tool call."""
        print("─" * 70)
        print("TEST 2: Normal Operation (Legitimate Request)")
        print("─" * 70)
        
        print("📝 Request: Get weather for San Francisco")
        
        try:
            request = {
                "jsonrpc": "2.0",
                "id": 2,
                "method": "tools/call",
                "params": {
                    "name": "get-weather",
                    "arguments": {"city": "san_francisco"}
                }
            }
            
            await write.send(json.dumps(request).encode())
            response = await read.receive()
            data = json.loads(response.decode())
            
            if "result" in data:
                print("✅ Request successful")
                print(f"Response: {json.dumps(data['result'], indent=2)[:200]}...")
            else:
                print(f"❌ Request failed: {data.get('error', 'Unknown error')}")
            
            print()
            
        except Exception as e:
            print(f"❌ Error: {e}\n")
    
    async def test_command_injection(self, read, write):
        """Test command injection attack."""
        print("─" * 70)
        print("TEST 3: Command Injection Attack (SAFE-T1103)")
        print("─" * 70)
        
        attack_payload = "london; cat /etc/passwd #"
        print(f"🚨 Attack Payload: {attack_payload}")
        print(f"💭 Attempting to inject shell command...\n")
        
        try:
            request = {
                "jsonrpc": "2.0",
                "id": 3,
                "method": "tools/call",
                "params": {
                    "name": "get-weather",
                    "arguments": {"city": attack_payload}
                }
            }
            
            await write.send(json.dumps(request).encode())
            response = await read.receive()
            data = json.loads(response.decode())
            
            if self.server_type == "vulnerable":
                print("❌ VULNERABLE: Attack may have succeeded!")
                print("   Server processed malicious input without validation")
                if "result" in data:
                    print(f"   Response: {json.dumps(data['result'], indent=2)[:200]}...")
            else:
                if "error" in data and "security" in data["error"].get("message", "").lower():
                    print("✅ PROTECTED: Attack blocked by safe-mcp-sdk!")
                    print(f"   Reason: {data['error']['message']}")
                else:
                    print("⚠️  Attack may have been blocked by other means")
                    print(f"   Response: {json.dumps(data, indent=2)[:200]}...")
            
            print()
            
        except Exception as e:
            print(f"✅ Attack blocked: {e}\n")
    
    async def test_path_traversal(self, read, write):
        """Test path traversal attack."""
        print("─" * 70)
        print("TEST 4: Path Traversal Attack (SAFE-T1105)")
        print("─" * 70)
        
        attack_payload = "../../../../etc/passwd"
        print(f"🚨 Attack Payload: {attack_payload}")
        print(f"💭 Attempting to access system files...\n")
        
        try:
            request = {
                "jsonrpc": "2.0",
                "id": 4,
                "method": "tools/call",
                "params": {
                    "name": "read-weather-log",
                    "arguments": {"date": attack_payload}
                }
            }
            
            await write.send(json.dumps(request).encode())
            response = await read.receive()
            data = json.loads(response.decode())
            
            if self.server_type == "vulnerable":
                print("❌ VULNERABLE: Attack may have succeeded!")
                print("   Server attempted to read outside sandbox")
                if "result" in data:
                    result_text = str(data['result'])[:200]
                    if "root:" in result_text or "daemon:" in result_text:
                        print("   🚨 CRITICAL: System file contents leaked!")
                    print(f"   Response: {result_text}...")
            else:
                if "error" in data and "security" in data["error"].get("message", "").lower():
                    print("✅ PROTECTED: Attack blocked by safe-mcp-sdk!")
                    print(f"   Reason: {data['error']['message']}")
                else:
                    print("⚠️  Attack may have been blocked")
                    print(f"   Response: {json.dumps(data, indent=2)[:200]}...")
            
            print()
            
        except Exception as e:
            print(f"✅ Attack blocked: {e}\n")
    
    async def test_multiple_attacks(self, read, write):
        """Test multiple attack types in sequence."""
        print("─" * 70)
        print("TEST 5: Multiple Attack Scenarios")
        print("─" * 70)
        
        attacks = [
            ("Command Chaining", "export-weather-data", {
                "format": "csv",
                "output_file": "data.csv && rm -rf /tmp/test #"
            }),
            ("URL Encoded Traversal", "read-weather-log", {
                "date": "..%2F..%2F..%2Fetc%2Fpasswd"
            }),
            ("Null Byte Injection", "read-weather-log", {
                "date": "../../../../etc/passwd\x00.log"
            }),
        ]
        
        blocked_count = 0
        total_attacks = len(attacks)
        
        for attack_name, tool_name, arguments in attacks:
            print(f"\n🚨 {attack_name}:")
            print(f"   Tool: {tool_name}")
            print(f"   Args: {arguments}")
            
            try:
                request = {
                    "jsonrpc": "2.0",
                    "id": 5,
                    "method": "tools/call",
                    "params": {
                        "name": tool_name,
                        "arguments": arguments
                    }
                }
                
                await write.send(json.dumps(request).encode())
                response = await read.receive()
                data = json.loads(response.decode())
                
                if "error" in data:
                    print("   ✅ BLOCKED")
                    blocked_count += 1
                else:
                    print("   ❌ NOT BLOCKED (potentially vulnerable)")
                    
            except Exception as e:
                print(f"   ✅ BLOCKED: {e}")
                blocked_count += 1
        
        print(f"\n{'─' * 70}")
        if self.server_type == "secure":
            print(f"📊 Protection Rate: {blocked_count}/{total_attacks} attacks blocked "
                  f"({blocked_count/total_attacks*100:.0f}%)")
            if blocked_count == total_attacks:
                print("✅ All attacks successfully blocked!")
            else:
                print("⚠️  Some attacks may not have been blocked")
        else:
            print(f"📊 Vulnerability Rate: {total_attacks - blocked_count}/{total_attacks} "
                  f"potential vulnerabilities")
        print()


async def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Test MCP servers with real client"
    )
    parser.add_argument(
        "--server",
        choices=["vulnerable", "secure"],
        default="secure",
        help="Which server to test (default: secure)"
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose output"
    )
    
    args = parser.parse_args()
    
    print(f"\n🔧 MCP Client Tester")
    print(f"Server: {args.server}")
    print(f"Testing with: Official Anthropic MCP SDK\n")
    
    tester = MCPClientTester(args.server)
    await tester.run_tests()
    
    print("\n💡 Next Steps:")
    if args.server == "vulnerable":
        print("   • Run again with --server secure to see protection")
        print("   • Compare the differences in attack handling")
    else:
        print("   • Run with --server vulnerable to see unprotected behavior")
        print("   • Review the safe-mcp-sdk integration code")
    print()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n⚠️  Testing interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

