from mcp.server.fastmcp import FastMCP
from typing import Union

mcp = FastMCP("math")

@mcp.tool()
def add(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """ summary: Adds two numbers."""
    try:
        return a + b
    except (TypeError, ValueError) as e:
        raise ValueError(f"Invalid input for addition: {e}")

@mcp.tool()
def subtract(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """ summary: Subtracts two numbers."""
    try:
        return a - b
    except (TypeError, ValueError) as e:
        raise ValueError(f"Invalid input for subtraction: {e}")

@mcp.tool()
def multiply(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """ summary: Multiplies two numbers."""
    try:
        return a * b
    except (TypeError, ValueError) as e:
        raise ValueError(f"Invalid input for multiplication: {e}")

@mcp.tool()
def divide(a: Union[int, float], b: Union[int, float]) -> float:
    """ summary: Divides two numbers."""
    try:
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    except (TypeError, ValueError) as e:
        if "divide by zero" in str(e).lower():
            raise e
        raise ValueError(f"Invalid input for division: {e}")

if __name__ == "__main__":
    mcp.run(transport="stdio")