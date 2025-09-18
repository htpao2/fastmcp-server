# MCP Server Framework

This repository contains a minimal yet complete framework for building a fastMCP (Model Context Protocol) server using the official Python SDK.

It provides a "Greeter" service as a starting point, which you can extend to build your own custom MCP servers.

## Prerequisites

- Python 3.10 or higher

## Installation

1.  **Clone the repository (if you haven't already):**
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Install the required dependencies:**
    This project uses the `mcp` library. You can install it using `pip`:
    ```bash
    pip install "mcp[cli]"
    ```

## Running the Server

The server is configured to run using the `stdio` (Standard I/O) transport layer. This means it communicates with a client process on the same machine over standard input and standard output.

To run the server, simply execute the `mcp_server.py` script:

```bash
python mcp_server.py
```

After running this command, the server will be active and waiting for a client to connect and send it JSON-RPC 2.0 messages.

## Framework Overview

The main logic is in `mcp_server.py`:

-   **`mcp = FastMCP(...)`**: Initializes the server with its name and description.
-   **`@mcp.tool()`**: This decorator is used to expose functions as "tools" that a client (like an LLM) can call. The function's docstring and type hints are automatically used to generate the tool's schema.
-   **`mcp.run(transport='stdio')`**: Starts the server. You can change the transport to `sse` (Server-Sent Events) for web-based use cases if needed.

## Next Steps

You can now customize this framework:
- Add your own tools by creating new functions and decorating them with `@mcp.tool()`.
- Implement more complex logic within your tools.
- Explore other MCP features like `Resources` and `Prompts` as described in the [official MCP documentation](https://mcp-docs.cn/).
