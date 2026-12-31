# Engineering Toolbox MCP

A hands-on implementation of the **Model Context Protocol (MCP)** using Python.

This project explores how AI applications can communicate with external tools, resources, and reusable prompts through a standardized protocol.

## Features

### Tools
- **Calculator:** Performs addition, subtraction, multiplication, and division.
- **Health Check:** Returns server health and timestamp information.

### Resources
- **Project Information:** Exposes engineering project documentation through an MCP resource URI.

### Prompts
- **Engineering Assistant:** Provides reusable instructions for a software engineering assistant.

## Tech Stack

- Python 3.12
- Model Context Protocol (MCP)
- MCP Python SDK
- JSON-RPC
- MCP Inspector

## Project Structure

```text
day-01-mcp-server/
├── server.py
├── requirements.txt
├── README.md
├── .gitignore
└── tests/
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/day-01-mcp-server.git
cd day-01-mcp-server
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Server

```bash
mcp dev server.py
```

This launches the MCP development environment and allows the server capabilities to be explored using MCP Inspector.

## Key Concepts Learned

- Model Context Protocol architecture
- MCP clients and servers
- Tools, resources, and prompts
- JSON-RPC communication
- Exposing Python functions as MCP tools
- Testing MCP server capabilities

## Learning Objective

Understand how AI applications can access external functionality and contextual information through a standardized protocol.

## Author

Rabail Anees

**Day 01 — AI Engineering Learning Journey**