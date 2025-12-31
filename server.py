"""
Simple MCP Server - Learning Example

This server exposes tools that can be called by AI agents or other MCP clients.
"""

from mcp.server.fastmcp import FastMCP

# Create the MCP server instance
# The name appears in client UIs and logs
mcp = FastMCP("sev-tickets")


# =============================================================================
# TOOLS - Actions that AI agents can execute
# =============================================================================

@mcp.tool()
def search_tickets(query: str, limit: int = 5) -> str:
    """
    Search for SEV tickets by keyword.
    
    Args:
        query: Search term to find relevant tickets
        limit: Maximum number of results to return (default: 5)
    
    Returns:
        Matching SEV tickets as formatted text
    """
    # TODO: Replace with actual vector DB query
    # For now, return mock data to demonstrate the structure
    
    mock_tickets = [
        {"id": "SEV-001", "title": "Database connection timeout", "severity": "P1"},
        {"id": "SEV-002", "title": "API latency spike", "severity": "P2"},
        {"id": "SEV-003", "title": "Memory leak in worker process", "severity": "P2"},
    ]
    
    # Simple mock "search" - filter by query
    results = [t for t in mock_tickets if query.lower() in t["title"].lower()][:limit]
    
    if not results:
        return f"No tickets found matching '{query}'"
    
    output = f"Found {len(results)} ticket(s):\n\n"
    for ticket in results:
        output += f"- [{ticket['severity']}] {ticket['id']}: {ticket['title']}\n"
    
    return output


@mcp.tool()
def get_ticket(ticket_id: str) -> str:
    """
    Get details for a specific SEV ticket.
    
    Args:
        ticket_id: The ticket ID (e.g., "SEV-001")
    
    Returns:
        Full ticket details
    """
    # TODO: Replace with actual DB lookup
    mock_db = {
        "SEV-001": {
            "id": "SEV-001",
            "title": "Database connection timeout",
            "severity": "P1",
            "status": "resolved",
            "description": "Production DB connections timing out under load",
            "root_cause": "Connection pool exhaustion due to leaked connections",
            "resolution": "Fixed connection cleanup in ORM layer",
        }
    }
    
    ticket = mock_db.get(ticket_id.upper())
    if not ticket:
        return f"Ticket {ticket_id} not found"
    
    return f"""
Ticket: {ticket['id']}
Title: {ticket['title']}
Severity: {ticket['severity']}
Status: {ticket['status']}

Description:
{ticket['description']}

Root Cause:
{ticket['root_cause']}

Resolution:
{ticket['resolution']}
""".strip()


# =============================================================================
# Run the server
# =============================================================================

if __name__ == "__main__":
    # This runs the server using stdio transport (standard for MCP)
    # The server communicates via stdin/stdout with the MCP client
    mcp.run()
