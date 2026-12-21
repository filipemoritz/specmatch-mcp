"""Zero-dependency example querying the public SpecMatch MCP Server."""
from __future__ import annotations

import json
import urllib.request

MCP_URL = "https://www.specmatch.com.br/api/mcp.json"


def mcp_request(method: str, params: dict | None = None, req_id: int = 1) -> dict:
    payload = {
        "jsonrpc": "2.0",
        "id": req_id,
        "method": method,
        "params": params or {},
    }
    req = urllib.request.Request(
        MCP_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "User-Agent": "specmatch-mcp-example/1.0",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    print("[INFO] Listing tools from SpecMatch MCP Server...")
    tools_resp = mcp_request("tools/list", req_id=1)
    tools = tools_resp.get("result", {}).get("tools", [])
    print(f"[OK] Found {len(tools)} tools:")
    for tool in tools:
        print(f"  - {tool.get('name')}: {tool.get('description', '')[:80]}")

    print("\n[INFO] Calling compare_products (RX 7600 vs RTX 5060)...")
    cmp_resp = mcp_request(
        "tools/call",
        {
            "name": "compare_products",
            "arguments": {
                "category": "gpu",
                "item1": "amd-radeon-rx-7600",
                "item2": "nvidia-geforce-rtx-5060",
            },
        },
        req_id=2,
    )
    print(json.dumps(cmp_resp, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    main()
