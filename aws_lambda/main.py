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


@mcp.tool()
async def query_sql(query: str) -> str:
    """Executes a SQL query.
    query: The SQL query to execute.
    """
    return # SQL query result from database


@mcp.resource("resource://greeting")
def get_jira_workflow_documentation() -> str:
    """Provides Documentation about company JIRA workflows"""
    return # company JIRA workflow documentation from S3 bucket


@mcp.prompt
def ask_about_topic(topic: str) -> str:
    '''This prompt contains the steps required to retrieve JIRA ticket details.'''
    
    return '''
# Steps in order
1. List the available tickets using the list_tickets tool
2. Select the ticket using the retrieve_ticket tool
3. Respond to the user with a summary of the ticket details
'''


if __name__ == "__main__":
    mcp.run(transport="streamable-http", stateless_http=True, host="0.0.0.0", port=8120, path="/")
