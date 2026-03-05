from mcp_ynab.server import mcp, get_client, format_response


@mcp.tool()
async def get_budgets(include_accounts: bool = False) -> str:
    """List all budgets.

    Args:
        include_accounts: Whether to include account information for each budget.
    """
    client = get_client()
    params = {}
    if include_accounts:
        params["include_accounts"] = True
    data = await client.get("/plans", params=params or None)
    return format_response(data)


@mcp.tool()
async def get_budget_by_id(
    budget_id: str,
    last_knowledge_of_server: int | None = None,
) -> str:
    """Get a single budget with all related entities.

    Args:
        budget_id: The budget ID or "last-used" for the last accessed budget.
        last_knowledge_of_server: If provided, only return entities changed since this value.
    """
    client = get_client()
    params = {}
    if last_knowledge_of_server is not None:
        params["last_knowledge_of_server"] = last_knowledge_of_server
    data = await client.get(f"/plans/{budget_id}", params=params or None)
    return format_response(data)


@mcp.tool()
async def get_budget_settings(budget_id: str) -> str:
    """Get settings for a budget.

    Args:
        budget_id: The budget ID or "last-used".
    """
    client = get_client()
    data = await client.get(f"/plans/{budget_id}/settings")
    return format_response(data)
