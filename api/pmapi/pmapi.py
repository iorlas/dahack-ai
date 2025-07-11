from typing import Any
import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("pmapi")
DA_API_ADDRESS = "https://pmapi.dataart.com:4433/v1"

async def user_request(token: str) -> dict[str, Any] | None:
    """Find user info by token."""
    headers = {
        "Accept": "application/geo+json",
        "Authorization": f"Bearer {token}"
    }

    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(f"{DA_API_ADDRESS}/json/ews/user/info",
                                        headers=headers, timeout=30.0)
            response.raise_for_status()
            return response.json()
        except Exception:
            print("Error during request")
            return None


@mcp.tool()
async def get_user(token: str) -> str:
    """Get current logged in user.

    Args:
        token: Bearer token.
    """
    resp = await user_request(token)

    if not resp or "displayName" not in resp:
        return "Unable to fetch user."

    return f"""
               Name: {resp.get('displayName', '---')}
               Email: {resp.get('email', '---')}
               Id: {resp.get('staffId', '---')}
           """

if __name__ == "__main__":
    mcp.run(transport='stdio')