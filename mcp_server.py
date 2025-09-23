"""
A minimal and complete framework for an MCP (Model Context Protocol) server.

This server provides a simple "Greeter" service with a single tool: `hello`.
It is built using the official `mcp` Python SDK and follows the patterns
from the official documentation.

This version is modified to use the SSE transport over HTTP, allowing it to be
load-balanced.

To run this server:
1. Make sure you have the dependencies installed: pip install -r requirements.txt
2. Execute the script with host and port: python mcp_server.py --port 8001
"""
import argparse
import uvicorn
import asyncio
from mcp.server.fastmcp import FastMCP
from mcp.server.sse import SseServerTransport
from starlette.applications import Starlette
from starlette.routing import Route, Mount

# 1. Initialize the FastMCP server with a unique name.
mcp = FastMCP("greeter-server")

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
    return f"Hello, {name}! This message is from an MCP server instance."

# 2. Set up the SSE transport
transport = SseServerTransport("/messages/")

# Define handler functions
async def handle_sse(request):
    """Handles the SSE connection from the client."""
    async with transport.connect_sse(
        request.scope, request.receive, request._send
    ) as streams:
        await mcp._mcp_server.run(
            streams[0], streams[1], mcp._mcp_server.create_initialization_options()
        )

# 3. Create a Starlette web application
app = Starlette(routes=[
    Route("/sse/", endpoint=handle_sse),
    Mount("/messages/", app=transport.handle_post_message),
])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the MCP Greeter Server with SSE transport.")
    parser.add_argument("--host", type=str, default="127.0.0.1", help="Host to bind the server to.")
    parser.add_argument("--port", type=int, default=8000, help="Port to bind the server to.")
    args = parser.parse_args()

    print(f"Starting MCP Greeter Server with SSE transport on {args.host}:{args.port}")
    print(f"SSE endpoint available at http://{args.host}:{args.port}/sse/")
    print("The server is now ready to accept HTTP connections.")

    # 4. Run the server using uvicorn
    uvicorn.run(app, host=args.host, port=args.port)
