# MCP Server Framework with Load Balancing

This repository contains a minimal yet complete framework for building a fastMCP (Model Context Protocol) server using the official Python SDK.

This version has been extended to support a load-balanced cluster of MCP servers, allowing for high availability and scalability.

## Architecture

The load-balanced setup consists of three main components:
1.  **MCP Server (`mcp_server.py`)**: A web-enabled MCP server that uses the Server-Sent Events (SSE) transport. It can be run as multiple instances on different ports.
2.  **Load Balancer (`load_balancer.py`)**: A simple round-robin load balancer that distributes incoming requests to the available MCP server instances.
3.  **Cluster Runner (`run_cluster.py`)**: A Python script to easily start and stop the entire cluster.

## Prerequisites

-   Python 3.10 or higher
-   `pip` for installing dependencies

## Installation

1.  **Clone the repository (if you haven't already):**
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Install the required dependencies:**
    This project uses `mcp`, `starlette`, `uvicorn`, and `aiohttp`. You can install them using the `requirements.txt` file:
    ```bash
    pip install -r requirements.txt
    ```

## Running the Server Cluster

The entire cluster (3 MCP server instances and 1 load balancer) can be started with a single command:

```bash
python run_cluster.py
```

This will:
1.  Install the dependencies.
2.  Start three MCP servers in the background on ports 8001, 8002, and 8003.
3.  Start the load balancer in the background on port 8000.

The load balancer will now accept requests and distribute them to the backend servers. You will see log output from both the load balancer and the individual server instances in the `logs/` directory.

To stop the cluster, simply press `Ctrl+C` in the terminal where `run_cluster.py` is running. The script will handle shutting down all the background server processes.

## Interacting with the Server

To interact with the load-balanced service, you need to connect your MCP client to the load balancer's address:

-   **URL**: `http://127.0.0.1:8000/sse/`

When you call the `hello` tool, the load balancer will forward your request to one of the backend servers.
