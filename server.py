
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("My First MCP Connector")


@mcp.tool()
def hello(name: str) -> str:
    """Say hello to a user."""
    return f"Hello {name}! Your MCP connector is working."


@mcp.tool()
def calculate_cgpa(gpas: list[float]) -> float:
    """Calculate average CGPA from semester GPAs."""
    if not gpas:
        raise ValueError("Please provide at least one GPA.")

    if any(gpa < 0 or gpa > 4 for gpa in gpas):
        raise ValueError("GPA must be between 0 and 4.")

    return round(sum(gpas) / len(gpas), 2)


@mcp.tool()
def save_note(note: str) -> str:
    """Save a note into notes.txt."""
    with open("notes.txt", "a") as file:
        file.write(note + "\n")

    return "Note saved successfully."


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
