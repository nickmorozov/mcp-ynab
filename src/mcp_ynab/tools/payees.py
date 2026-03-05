from mcp_ynab.server import mcp, get_client, format_response


@mcp.tool()
async def get_payees(
    budget_id: str,
    last_knowledge_of_server: int | None = None,
) -> str:
    """List all payees for a budget.

    Args:
        budget_id: The budget ID or "last-used".
        last_knowledge_of_server: If provided, only return entities changed since this value.
    """
    client = get_client()
    params = {}
    if last_knowledge_of_server is not None:
        params["last_knowledge_of_server"] = last_knowledge_of_server
    data = await client.get(f"/plans/{budget_id}/payees", params=params or None)
    return format_response(data)


@mcp.tool()
async def get_payee_by_id(budget_id: str, payee_id: str) -> str:
    """Get a single payee.

    Args:
        budget_id: The budget ID or "last-used".
        payee_id: The payee ID.
    """
    client = get_client()
    data = await client.get(f"/plans/{budget_id}/payees/{payee_id}")
    return format_response(data)


@mcp.tool()
async def update_payee(
    budget_id: str,
    payee_id: str,
    name: str,
) -> str:
    """Update a payee.

    Args:
        budget_id: The budget ID or "last-used".
        payee_id: The payee ID.
        name: New name for the payee.
    """
    client = get_client()
    data = await client.patch(
        f"/plans/{budget_id}/payees/{payee_id}",
        json={"payee": {"name": name}},
    )
    return format_response(data)


@mcp.tool()
async def get_payee_locations(budget_id: str) -> str:
    """List all payee locations for a budget.

    Args:
        budget_id: The budget ID or "last-used".
    """
    client = get_client()
    data = await client.get(f"/plans/{budget_id}/payee_locations")
    return format_response(data)


@mcp.tool()
async def get_payee_location_by_id(
    budget_id: str,
    payee_location_id: str,
) -> str:
    """Get a single payee location.

    Args:
        budget_id: The budget ID or "last-used".
        payee_location_id: The payee location ID.
    """
    client = get_client()
    data = await client.get(
        f"/plans/{budget_id}/payee_locations/{payee_location_id}"
    )
    return format_response(data)


@mcp.tool()
async def get_payee_locations_by_payee(
    budget_id: str,
    payee_id: str,
) -> str:
    """List all locations for a specific payee.

    Args:
        budget_id: The budget ID or "last-used".
        payee_id: The payee ID.
    """
    client = get_client()
    data = await client.get(
        f"/plans/{budget_id}/payees/{payee_id}/payee_locations"
    )
    return format_response(data)
