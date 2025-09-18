"""
A minimal and complete framework for an MCP (Model Context Protocol) server.

This server provides a simple "Greeter" service with a single tool: `hello`.
It is built using the official `mcp` Python SDK and follows the patterns
from the official documentation.

To run this server:
1. Make sure you have the dependencies installed: pip install "mcp[cli]"
2. Execute the script: python mcp_server.py
"""

from mcp.server.fastmcp import FastMCP

# 1. Initialize the FastMCP server with a unique name.
# This name is used by clients to identify the server.
mcp = FastMCP(
    "greeter-server",
    title="Greeter Server",
    description="A simple MCP server that can greet users.",
    version="1.0.0"
)

@mcp.tool()
async def hello(name: str) -> str:
    """
    Greets the user by their name.

    Args:
        name: The name of the person to greet.

    Returns:
        A personalized greeting message.
    """
    print(f"Tool 'hello' was called with name: {name}")
    return f"Hello, {name}! This message is from the MCP server."

if __name__ == "__main__":
    # 2. Run the server.
    # The `stdio` transport is used for local communication, where the server
    # communicates with a client over standard input/output. This is the
    # simplest transport and is ideal for local tools and desktop integrations.
    # Other transports like 'sse' (Server-Sent Events) can be used for web
    # scenarios.
    print("Starting MCP Greeter Server with stdio transport...")
    print("The server is now waiting for a client to connect and send JSON-RPC messages.")
    mcp.run(transport='stdio')
