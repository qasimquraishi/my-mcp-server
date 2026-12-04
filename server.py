
from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings

mcp = FastMCP(
    "My First MCP Connector",
    transport_security=TransportSecuritySettings(
        enable_dns_rebinding_protection=True,
        allowed_hosts=[
            "my-mcp-server-k11n.vercel.app",
        ],
        allowed_origins=[
            "https://my-mcp-server-k11n.vercel.app",
        ],
    ),
)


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


app = mcp.streamable_http_app()


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
