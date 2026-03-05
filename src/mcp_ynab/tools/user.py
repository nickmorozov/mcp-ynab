from mcp_ynab.server import mcp, get_client, format_response


@mcp.tool()
async def get_user() -> str:
    """Get the authenticated user's information."""
    client = get_client()
    data = await client.get("/user")
    return format_response(data)
