from mcp.server import MCPServer
from datetime import datetime, timezone

mcp = MCPServer("Engineering Toolbox")


# TOOL 1: Calculator
@mcp.tool()
def calculate(a: float, b: float, operation: str) -> dict:
    """
    Perform a mathematical calculation.

    Supported operations: add, subtract, multiply, divide.
    """

    if operation == "add":
        result = a + b

    elif operation == "subtract":
        result = a - b

    elif operation == "multiply":
        result = a * b

    elif operation == "divide":
        if b == 0:
            raise ValueError("Cannot divide by zero")
        result = a / b

    else:
        raise ValueError("Unsupported operation")

    return {
        "a": a,
        "b": b,
        "operation": operation,
        "result": result
    }


# TOOL 2: Server health check
@mcp.tool()
def check_server_health() -> dict:
    """
    Check whether the Engineering Toolbox server is running.
    """

    return {
        "status": "healthy",
        "service": "Engineering Toolbox",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


# RESOURCE: Project information
@mcp.resource("project://engineering-toolbox")
def get_project_info() -> str:
    """
    Provide information about this engineering project.
    """

    return """
    Project: Engineering Toolbox MCP

    Purpose:
    Demonstrate Model Context Protocol using Python.

    Technologies:
    Python, MCP, JSON-RPC.

    Capabilities:
    - Mathematical calculations
    - Server health monitoring
    - Engineering information access
    """


# PROMPT: Engineering assistant
@mcp.prompt()
def engineering_assistant(question: str) -> str:
    """
    Generate instructions for an engineering assistant.
    """

    return f"""
    You are a helpful software engineering assistant.

    Explain technical concepts clearly.
    Use practical examples.
    Explain trade-offs where relevant.

    User question: {question}
    """