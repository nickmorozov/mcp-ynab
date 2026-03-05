import os
import json

from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP

from mcp_ynab.client import YNABClient

load_dotenv()

mcp = FastMCP(
    "ynab",
    instructions="MCP server for the YNAB (You Need A Budget) API. Amounts are in milliunits (1000 = $1.00). Use budget_id='last-used' for the most recently accessed budget.",
)

_client: YNABClient | None = None


def get_client() -> YNABClient:
    global _client
    if _client is None:
        token = os.environ.get("YNAB_API_TOKEN")
        if not token:
            raise ValueError(
                "YNAB_API_TOKEN environment variable is required. "
                "Get a token at https://app.ynab.com/settings/developer"
            )
        _client = YNABClient(token)
    return _client


def format_response(data: dict) -> str:
    return json.dumps(data, indent=2)


# Import tool modules to register them
from mcp_ynab.tools import (  # noqa: E402, F401
    user,
    budgets,
    accounts,
    categories,
    payees,
    transactions,
    scheduled,
    months,
    money_movements,
)


def main():
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
