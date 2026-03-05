from mcp_ynab.server import mcp, get_client, format_response


@mcp.tool()
async def get_accounts(
    budget_id: str,
    last_knowledge_of_server: int | None = None,
) -> str:
    """List all accounts for a budget.

    Args:
        budget_id: The budget ID or "last-used".
        last_knowledge_of_server: If provided, only return entities changed since this value.
    """
    client = get_client()
    params = {}
    if last_knowledge_of_server is not None:
        params["last_knowledge_of_server"] = last_knowledge_of_server
    data = await client.get(f"/plans/{budget_id}/accounts", params=params or None)
    return format_response(data)


@mcp.tool()
async def create_account(
    budget_id: str,
    name: str,
    type: str,
    balance: int,
) -> str:
    """Create a new account in a budget.

    Args:
        budget_id: The budget ID or "last-used".
        name: The name of the account.
        type: Account type (checking, savings, cash, creditCard, lineOfCredit, otherAsset, otherLiability, mortgage, autoLoan, studentLoan, personalLoan, medicalDebt, otherDebt).
        balance: The initial balance in milliunits (e.g., 1000 = $1.00).
    """
    client = get_client()
    data = await client.post(
        f"/plans/{budget_id}/accounts",
        json={"account": {"name": name, "type": type, "balance": balance}},
    )
    return format_response(data)


@mcp.tool()
async def get_account_by_id(budget_id: str, account_id: str) -> str:
    """Get a single account.

    Args:
        budget_id: The budget ID or "last-used".
        account_id: The account ID.
    """
    client = get_client()
    data = await client.get(f"/plans/{budget_id}/accounts/{account_id}")
    return format_response(data)
