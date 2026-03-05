from mcp_ynab.server import mcp, get_client, format_response


@mcp.tool()
async def get_transactions(
    budget_id: str,
    since_date: str | None = None,
    type: str | None = None,
    last_knowledge_of_server: int | None = None,
) -> str:
    """List all transactions for a budget.

    Args:
        budget_id: The budget ID or "last-used".
        since_date: Only return transactions on or after this date (ISO format, e.g. "2024-01-15").
        type: Filter by type: "uncategorized" or "unapproved".
        last_knowledge_of_server: If provided, only return entities changed since this value.
    """
    client = get_client()
    params = {}
    if since_date is not None:
        params["since_date"] = since_date
    if type is not None:
        params["type"] = type
    if last_knowledge_of_server is not None:
        params["last_knowledge_of_server"] = last_knowledge_of_server
    data = await client.get(
        f"/plans/{budget_id}/transactions", params=params or None
    )
    return format_response(data)


@mcp.tool()
async def create_transaction(
    budget_id: str,
    account_id: str,
    amount: int,
    date: str,
    payee_name: str | None = None,
    payee_id: str | None = None,
    category_id: str | None = None,
    memo: str | None = None,
    cleared: str | None = None,
    approved: bool | None = None,
    flag_color: str | None = None,
    flag_name: str | None = None,
) -> str:
    """Create a new transaction.

    Args:
        budget_id: The budget ID or "last-used".
        account_id: The account ID for this transaction.
        amount: The amount in milliunits (e.g., -50000 = -$50.00 for an outflow, 50000 = $50.00 for an inflow).
        date: The transaction date (ISO format, e.g. "2024-01-15").
        payee_name: The payee name. If provided and no matching payee exists, one will be created.
        payee_id: The payee ID. Use this or payee_name, not both.
        category_id: The category ID for this transaction.
        memo: A memo for this transaction.
        cleared: Cleared status: "cleared", "uncleared", or "reconciled".
        approved: Whether the transaction is approved.
        flag_color: Flag color: "red", "orange", "yellow", "green", "blue", or "purple".
        flag_name: Flag name for the transaction.
    """
    client = get_client()
    txn: dict = {
        "account_id": account_id,
        "amount": amount,
        "date": date,
    }
    if payee_name is not None:
        txn["payee_name"] = payee_name
    if payee_id is not None:
        txn["payee_id"] = payee_id
    if category_id is not None:
        txn["category_id"] = category_id
    if memo is not None:
        txn["memo"] = memo
    if cleared is not None:
        txn["cleared"] = cleared
    if approved is not None:
        txn["approved"] = approved
    if flag_color is not None:
        txn["flag_color"] = flag_color
    if flag_name is not None:
        txn["flag_name"] = flag_name
    data = await client.post(
        f"/plans/{budget_id}/transactions",
        json={"transaction": txn},
    )
    return format_response(data)


@mcp.tool()
async def create_transactions(
    budget_id: str,
    transactions: list[dict],
) -> str:
    """Create multiple transactions at once.

    Args:
        budget_id: The budget ID or "last-used".
        transactions: A list of transaction objects. Each must have account_id, amount (milliunits), and date. Optional: payee_name, payee_id, category_id, memo, cleared, approved, flag_color, flag_name.
    """
    client = get_client()
    data = await client.post(
        f"/plans/{budget_id}/transactions",
        json={"transactions": transactions},
    )
    return format_response(data)


@mcp.tool()
async def update_transaction(
    budget_id: str,
    transaction_id: str,
    account_id: str | None = None,
    amount: int | None = None,
    date: str | None = None,
    payee_name: str | None = None,
    payee_id: str | None = None,
    category_id: str | None = None,
    memo: str | None = None,
    cleared: str | None = None,
    approved: bool | None = None,
    flag_color: str | None = None,
    flag_name: str | None = None,
) -> str:
    """Update an existing transaction.

    Args:
        budget_id: The budget ID or "last-used".
        transaction_id: The transaction ID.
        account_id: The account ID.
        amount: The amount in milliunits.
        date: The transaction date (ISO format).
        payee_name: The payee name.
        payee_id: The payee ID.
        category_id: The category ID.
        memo: A memo for this transaction.
        cleared: Cleared status: "cleared", "uncleared", or "reconciled".
        approved: Whether the transaction is approved.
        flag_color: Flag color: "red", "orange", "yellow", "green", "blue", or "purple".
        flag_name: Flag name for the transaction.
    """
    client = get_client()
    txn: dict = {}
    if account_id is not None:
        txn["account_id"] = account_id
    if amount is not None:
        txn["amount"] = amount
    if date is not None:
        txn["date"] = date
    if payee_name is not None:
        txn["payee_name"] = payee_name
    if payee_id is not None:
        txn["payee_id"] = payee_id
    if category_id is not None:
        txn["category_id"] = category_id
    if memo is not None:
        txn["memo"] = memo
    if cleared is not None:
        txn["cleared"] = cleared
    if approved is not None:
        txn["approved"] = approved
    if flag_color is not None:
        txn["flag_color"] = flag_color
    if flag_name is not None:
        txn["flag_name"] = flag_name
    data = await client.put(
        f"/plans/{budget_id}/transactions/{transaction_id}",
        json={"transaction": txn},
    )
    return format_response(data)


@mcp.tool()
async def update_transactions(
    budget_id: str,
    transactions: list[dict],
) -> str:
    """Update multiple transactions at once.

    Args:
        budget_id: The budget ID or "last-used".
        transactions: A list of transaction objects with id or import_id for lookup, plus fields to update.
    """
    client = get_client()
    data = await client.patch(
        f"/plans/{budget_id}/transactions",
        json={"transactions": transactions},
    )
    return format_response(data)


@mcp.tool()
async def delete_transaction(budget_id: str, transaction_id: str) -> str:
    """Delete a transaction.

    Args:
        budget_id: The budget ID or "last-used".
        transaction_id: The transaction ID.
    """
    client = get_client()
    data = await client.delete(
        f"/plans/{budget_id}/transactions/{transaction_id}"
    )
    return format_response(data)


@mcp.tool()
async def get_transaction_by_id(budget_id: str, transaction_id: str) -> str:
    """Get a single transaction.

    Args:
        budget_id: The budget ID or "last-used".
        transaction_id: The transaction ID.
    """
    client = get_client()
    data = await client.get(
        f"/plans/{budget_id}/transactions/{transaction_id}"
    )
    return format_response(data)


@mcp.tool()
async def import_transactions(budget_id: str) -> str:
    """Import transactions from linked bank accounts.

    Args:
        budget_id: The budget ID or "last-used".
    """
    client = get_client()
    data = await client.post(f"/plans/{budget_id}/transactions/import")
    return format_response(data)


@mcp.tool()
async def get_transactions_by_account(
    budget_id: str,
    account_id: str,
    since_date: str | None = None,
    type: str | None = None,
    last_knowledge_of_server: int | None = None,
) -> str:
    """List all transactions for a specific account.

    Args:
        budget_id: The budget ID or "last-used".
        account_id: The account ID.
        since_date: Only return transactions on or after this date (ISO format).
        type: Filter by type: "uncategorized" or "unapproved".
        last_knowledge_of_server: If provided, only return entities changed since this value.
    """
    client = get_client()
    params = {}
    if since_date is not None:
        params["since_date"] = since_date
    if type is not None:
        params["type"] = type
    if last_knowledge_of_server is not None:
        params["last_knowledge_of_server"] = last_knowledge_of_server
    data = await client.get(
        f"/plans/{budget_id}/accounts/{account_id}/transactions",
        params=params or None,
    )
    return format_response(data)


@mcp.tool()
async def get_transactions_by_category(
    budget_id: str,
    category_id: str,
    since_date: str | None = None,
    type: str | None = None,
    last_knowledge_of_server: int | None = None,
) -> str:
    """List all transactions for a specific category.

    Args:
        budget_id: The budget ID or "last-used".
        category_id: The category ID.
        since_date: Only return transactions on or after this date (ISO format).
        type: Filter by type: "uncategorized" or "unapproved".
        last_knowledge_of_server: If provided, only return entities changed since this value.
    """
    client = get_client()
    params = {}
    if since_date is not None:
        params["since_date"] = since_date
    if type is not None:
        params["type"] = type
    if last_knowledge_of_server is not None:
        params["last_knowledge_of_server"] = last_knowledge_of_server
    data = await client.get(
        f"/plans/{budget_id}/categories/{category_id}/transactions",
        params=params or None,
    )
    return format_response(data)


@mcp.tool()
async def get_transactions_by_payee(
    budget_id: str,
    payee_id: str,
    since_date: str | None = None,
    type: str | None = None,
    last_knowledge_of_server: int | None = None,
) -> str:
    """List all transactions for a specific payee.

    Args:
        budget_id: The budget ID or "last-used".
        payee_id: The payee ID.
        since_date: Only return transactions on or after this date (ISO format).
        type: Filter by type: "uncategorized" or "unapproved".
        last_knowledge_of_server: If provided, only return entities changed since this value.
    """
    client = get_client()
    params = {}
    if since_date is not None:
        params["since_date"] = since_date
    if type is not None:
        params["type"] = type
    if last_knowledge_of_server is not None:
        params["last_knowledge_of_server"] = last_knowledge_of_server
    data = await client.get(
        f"/plans/{budget_id}/payees/{payee_id}/transactions",
        params=params or None,
    )
    return format_response(data)


@mcp.tool()
async def get_transactions_by_month(
    budget_id: str,
    month: str,
    since_date: str | None = None,
    type: str | None = None,
    last_knowledge_of_server: int | None = None,
) -> str:
    """List all transactions for a specific month.

    Args:
        budget_id: The budget ID or "last-used".
        month: The budget month (ISO date, e.g. "2024-01-01" or "current").
        since_date: Only return transactions on or after this date (ISO format).
        type: Filter by type: "uncategorized" or "unapproved".
        last_knowledge_of_server: If provided, only return entities changed since this value.
    """
    client = get_client()
    params = {}
    if since_date is not None:
        params["since_date"] = since_date
    if type is not None:
        params["type"] = type
    if last_knowledge_of_server is not None:
        params["last_knowledge_of_server"] = last_knowledge_of_server
    data = await client.get(
        f"/plans/{budget_id}/months/{month}/transactions",
        params=params or None,
    )
    return format_response(data)
