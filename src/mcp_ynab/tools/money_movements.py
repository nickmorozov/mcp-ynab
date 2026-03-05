from mcp_ynab.server import mcp, get_client, format_response


@mcp.tool()
async def get_money_movements(budget_id: str) -> str:
    """List all money movements for a budget.

    Args:
        budget_id: The budget ID or "last-used".
    """
    client = get_client()
    data = await client.get(f"/plans/{budget_id}/money_movements")
    return format_response(data)


@mcp.tool()
async def get_money_movements_by_month(budget_id: str, month: str) -> str:
    """List money movements for a specific month.

    Args:
        budget_id: The budget ID or "last-used".
        month: The budget month (ISO date, e.g. "2024-01-01" or "current").
    """
    client = get_client()
    data = await client.get(
        f"/plans/{budget_id}/months/{month}/money_movements"
    )
    return format_response(data)


@mcp.tool()
async def get_money_movement_groups(budget_id: str) -> str:
    """List all money movement groups for a budget.

    Args:
        budget_id: The budget ID or "last-used".
    """
    client = get_client()
    data = await client.get(f"/plans/{budget_id}/money_movement_groups")
    return format_response(data)


@mcp.tool()
async def get_money_movement_groups_by_month(
    budget_id: str,
    month: str,
) -> str:
    """List money movement groups for a specific month.

    Args:
        budget_id: The budget ID or "last-used".
        month: The budget month (ISO date, e.g. "2024-01-01" or "current").
    """
    client = get_client()
    data = await client.get(
        f"/plans/{budget_id}/months/{month}/money_movement_groups"
    )
    return format_response(data)
