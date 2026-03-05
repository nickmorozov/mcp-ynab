from mcp_ynab.server import mcp, get_client, format_response


@mcp.tool()
async def get_scheduled_transactions(
    budget_id: str,
    last_knowledge_of_server: int | None = None,
) -> str:
    """List all scheduled transactions for a budget.

    Args:
        budget_id: The budget ID or "last-used".
        last_knowledge_of_server: If provided, only return entities changed since this value.
    """
    client = get_client()
    params = {}
    if last_knowledge_of_server is not None:
        params["last_knowledge_of_server"] = last_knowledge_of_server
    data = await client.get(
        f"/plans/{budget_id}/scheduled_transactions", params=params or None
    )
    return format_response(data)


@mcp.tool()
async def create_scheduled_transaction(
    budget_id: str,
    account_id: str,
    amount: int,
    date_first: str,
    frequency: str,
    payee_name: str | None = None,
    payee_id: str | None = None,
    category_id: str | None = None,
    memo: str | None = None,
    flag_color: str | None = None,
) -> str:
    """Create a scheduled (recurring) transaction.

    Args:
        budget_id: The budget ID or "last-used".
        account_id: The account ID.
        amount: The amount in milliunits (e.g., -50000 = -$50.00 for an outflow).
        date_first: The first date for this scheduled transaction (ISO format, must be in the future).
        frequency: Recurrence frequency: "never", "daily", "weekly", "everyOtherWeek", "twiceAMonth", "every4Weeks", "monthly", "everyOtherMonth", "every3Months", "every4Months", "twiceAYear", "yearly", "everyOtherYear".
        payee_name: The payee name.
        payee_id: The payee ID.
        category_id: The category ID.
        memo: A memo for this scheduled transaction.
        flag_color: Flag color: "red", "orange", "yellow", "green", "blue", or "purple".
    """
    client = get_client()
    txn: dict = {
        "account_id": account_id,
        "amount": amount,
        "date_first": date_first,
        "frequency": frequency,
    }
    if payee_name is not None:
        txn["payee_name"] = payee_name
    if payee_id is not None:
        txn["payee_id"] = payee_id
    if category_id is not None:
        txn["category_id"] = category_id
    if memo is not None:
        txn["memo"] = memo
    if flag_color is not None:
        txn["flag_color"] = flag_color
    data = await client.post(
        f"/plans/{budget_id}/scheduled_transactions",
        json={"scheduled_transaction": txn},
    )
    return format_response(data)


@mcp.tool()
async def get_scheduled_transaction_by_id(
    budget_id: str,
    scheduled_transaction_id: str,
) -> str:
    """Get a single scheduled transaction.

    Args:
        budget_id: The budget ID or "last-used".
        scheduled_transaction_id: The scheduled transaction ID.
    """
    client = get_client()
    data = await client.get(
        f"/plans/{budget_id}/scheduled_transactions/{scheduled_transaction_id}"
    )
    return format_response(data)


@mcp.tool()
async def update_scheduled_transaction(
    budget_id: str,
    scheduled_transaction_id: str,
    account_id: str | None = None,
    amount: int | None = None,
    date_first: str | None = None,
    frequency: str | None = None,
    payee_name: str | None = None,
    payee_id: str | None = None,
    category_id: str | None = None,
    memo: str | None = None,
    flag_color: str | None = None,
) -> str:
    """Update a scheduled transaction.

    Args:
        budget_id: The budget ID or "last-used".
        scheduled_transaction_id: The scheduled transaction ID.
        account_id: The account ID.
        amount: The amount in milliunits.
        date_first: The first date (ISO format).
        frequency: Recurrence frequency.
        payee_name: The payee name.
        payee_id: The payee ID.
        category_id: The category ID.
        memo: A memo.
        flag_color: Flag color.
    """
    client = get_client()
    txn: dict = {}
    if account_id is not None:
        txn["account_id"] = account_id
    if amount is not None:
        txn["amount"] = amount
    if date_first is not None:
        txn["date_first"] = date_first
    if frequency is not None:
        txn["frequency"] = frequency
    if payee_name is not None:
        txn["payee_name"] = payee_name
    if payee_id is not None:
        txn["payee_id"] = payee_id
    if category_id is not None:
        txn["category_id"] = category_id
    if memo is not None:
        txn["memo"] = memo
    if flag_color is not None:
        txn["flag_color"] = flag_color
    data = await client.put(
        f"/plans/{budget_id}/scheduled_transactions/{scheduled_transaction_id}",
        json={"scheduled_transaction": txn},
    )
    return format_response(data)


@mcp.tool()
async def delete_scheduled_transaction(
    budget_id: str,
    scheduled_transaction_id: str,
) -> str:
    """Delete a scheduled transaction.

    Args:
        budget_id: The budget ID or "last-used".
        scheduled_transaction_id: The scheduled transaction ID.
    """
    client = get_client()
    data = await client.delete(
        f"/plans/{budget_id}/scheduled_transactions/{scheduled_transaction_id}"
    )
    return format_response(data)
