from mcp_ynab.server import mcp, get_client, format_response


@mcp.tool()
async def get_categories(
    budget_id: str,
    last_knowledge_of_server: int | None = None,
) -> str:
    """List all categories grouped by category group for a budget.

    Args:
        budget_id: The budget ID or "last-used".
        last_knowledge_of_server: If provided, only return entities changed since this value.
    """
    client = get_client()
    params = {}
    if last_knowledge_of_server is not None:
        params["last_knowledge_of_server"] = last_knowledge_of_server
    data = await client.get(f"/plans/{budget_id}/categories", params=params or None)
    return format_response(data)


@mcp.tool()
async def create_category(
    budget_id: str,
    name: str,
    category_group_id: str,
) -> str:
    """Create a new category.

    Args:
        budget_id: The budget ID or "last-used".
        name: The name of the category.
        category_group_id: The category group to add this category to.
    """
    client = get_client()
    data = await client.post(
        f"/plans/{budget_id}/categories",
        json={"category": {"name": name, "category_group_id": category_group_id}},
    )
    return format_response(data)


@mcp.tool()
async def get_category_by_id(budget_id: str, category_id: str) -> str:
    """Get a single category.

    Args:
        budget_id: The budget ID or "last-used".
        category_id: The category ID.
    """
    client = get_client()
    data = await client.get(f"/plans/{budget_id}/categories/{category_id}")
    return format_response(data)


@mcp.tool()
async def update_category(
    budget_id: str,
    category_id: str,
    name: str | None = None,
    note: str | None = None,
) -> str:
    """Update a category.

    Args:
        budget_id: The budget ID or "last-used".
        category_id: The category ID.
        name: New name for the category.
        note: New note for the category.
    """
    client = get_client()
    body: dict = {}
    if name is not None:
        body["name"] = name
    if note is not None:
        body["note"] = note
    data = await client.patch(
        f"/plans/{budget_id}/categories/{category_id}",
        json={"category": body},
    )
    return format_response(data)


@mcp.tool()
async def get_month_category(
    budget_id: str,
    month: str,
    category_id: str,
) -> str:
    """Get a single category for a specific month.

    Args:
        budget_id: The budget ID or "last-used".
        month: The budget month (ISO date, e.g. "2024-01-01" or "current").
        category_id: The category ID.
    """
    client = get_client()
    data = await client.get(
        f"/plans/{budget_id}/months/{month}/categories/{category_id}"
    )
    return format_response(data)


@mcp.tool()
async def update_month_category(
    budget_id: str,
    month: str,
    category_id: str,
    budgeted: int,
) -> str:
    """Update the budgeted amount for a category in a specific month.

    Args:
        budget_id: The budget ID or "last-used".
        month: The budget month (ISO date, e.g. "2024-01-01" or "current").
        category_id: The category ID.
        budgeted: The budgeted amount in milliunits (e.g., 50000 = $50.00).
    """
    client = get_client()
    data = await client.patch(
        f"/plans/{budget_id}/months/{month}/categories/{category_id}",
        json={"category": {"budgeted": budgeted}},
    )
    return format_response(data)


@mcp.tool()
async def create_category_group(
    budget_id: str,
    name: str,
) -> str:
    """Create a new category group.

    Args:
        budget_id: The budget ID or "last-used".
        name: The name of the category group.
    """
    client = get_client()
    data = await client.post(
        f"/plans/{budget_id}/category_groups",
        json={"category_group": {"name": name}},
    )
    return format_response(data)


@mcp.tool()
async def update_category_group(
    budget_id: str,
    category_group_id: str,
    name: str,
) -> str:
    """Update a category group.

    Args:
        budget_id: The budget ID or "last-used".
        category_group_id: The category group ID.
        name: New name for the category group.
    """
    client = get_client()
    data = await client.patch(
        f"/plans/{budget_id}/category_groups/{category_group_id}",
        json={"category_group": {"name": name}},
    )
    return format_response(data)
