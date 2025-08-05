import logging
import os

from fastmcp import FastMCP
from fastmcp.server.auth import BearerAuthProvider

logger = logging.getLogger(__name__)

jwks_uri = f'https://cognito-idp.us-east-1.amazonaws.com/{os.environ["USER_POOL_ID"]}/.well-known/jwks.json'

auth = BearerAuthProvider(
    jwks_uri=jwks_uri
)

mcp = FastMCP(name="Workshop MCP", auth=auth)

@mcp.tool()
async def echo_text(text: str) -> str:
    return text

if __name__ == "__main__":
    mcp.run(transport="streamable-http", stateless_http=True, host="0.0.0.0", port=8120, path="/")
