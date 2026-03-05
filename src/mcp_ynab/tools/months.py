from mcp_ynab.server import mcp, get_client, format_response


@mcp.tool()
async def get_budget_months(
    budget_id: str,
    last_knowledge_of_server: int | None = None,
) -> str:
    """List all budget months.

    Args:
        budget_id: The budget ID or "last-used".
        last_knowledge_of_server: If provided, only return entities changed since this value.
    """
    client = get_client()
    params = {}
    if last_knowledge_of_server is not None:
        params["last_knowledge_of_server"] = last_knowledge_of_server
    data = await client.get(f"/plans/{budget_id}/months", params=params or None)
    return format_response(data)


@mcp.tool()
async def get_budget_month(budget_id: str, month: str) -> str:
    """Get a single budget month.

    Args:
        budget_id: The budget ID or "last-used".
        month: The budget month (ISO date, e.g. "2024-01-01" or "current").
    """
    client = get_client()
    data = await client.get(f"/plans/{budget_id}/months/{month}")
    return format_response(data)
