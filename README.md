# mcp-ynab

An MCP (Model Context Protocol) server that provides full access to the [YNAB API](https://api.ynab.com), enabling AI assistants to manage your budgets, accounts, transactions, and more through natural language.

## Setup

### 1. Get a YNAB Personal Access Token

Go to [YNAB Developer Settings](https://app.ynab.com/settings/developer) and create a new Personal Access Token.

### 2. Install

```bash
pip install -e .
```

### 3. Configure

Create a `.env` file in the project root (or set the environment variable):

```bash
cp .env.example .env
# Edit .env and add your token
```

### 4. Run

```bash
mcp-ynab
```

Or with the MCP CLI:

```bash
mcp run mcp_ynab.server:mcp
```

### Claude Desktop Configuration

Add to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "ynab": {
      "command": "mcp-ynab",
      "env": {
        "YNAB_API_TOKEN": "your_token_here"
      }
    }
  }
}
```

Or if running from source:

```json
{
  "mcpServers": {
    "ynab": {
      "command": "python",
      "args": ["-m", "mcp_ynab.server"],
      "cwd": "/path/to/mcp-ynab",
      "env": {
        "YNAB_API_TOKEN": "your_token_here"
      }
    }
  }
}
```

## Available Tools

### User
| Tool | Description |
|------|-------------|
| `get_user` | Get authenticated user info |

### Budgets
| Tool | Description |
|------|-------------|
| `get_budgets` | List all budgets |
| `get_budget_by_id` | Get a single budget with all entities |
| `get_budget_settings` | Get budget settings |

### Accounts
| Tool | Description |
|------|-------------|
| `get_accounts` | List all accounts for a budget |
| `create_account` | Create a new account |
| `get_account_by_id` | Get a single account |

### Categories
| Tool | Description |
|------|-------------|
| `get_categories` | List all categories grouped by category group |
| `create_category` | Create a new category |
| `get_category_by_id` | Get a single category |
| `update_category` | Update a category |
| `get_month_category` | Get category for a specific month |
| `update_month_category` | Update budgeted amount for a month |
| `create_category_group` | Create a new category group |
| `update_category_group` | Update a category group |

### Payees
| Tool | Description |
|------|-------------|
| `get_payees` | List all payees |
| `get_payee_by_id` | Get a single payee |
| `update_payee` | Update a payee |
| `get_payee_locations` | List all payee locations |
| `get_payee_location_by_id` | Get a single payee location |
| `get_payee_locations_by_payee` | List locations for a specific payee |

### Transactions
| Tool | Description |
|------|-------------|
| `get_transactions` | List all transactions |
| `create_transaction` | Create a single transaction |
| `create_transactions` | Create multiple transactions |
| `update_transaction` | Update a transaction |
| `update_transactions` | Update multiple transactions |
| `delete_transaction` | Delete a transaction |
| `get_transaction_by_id` | Get a single transaction |
| `import_transactions` | Import from linked bank accounts |
| `get_transactions_by_account` | List transactions for an account |
| `get_transactions_by_category` | List transactions for a category |
| `get_transactions_by_payee` | List transactions for a payee |
| `get_transactions_by_month` | List transactions for a month |

### Scheduled Transactions
| Tool | Description |
|------|-------------|
| `get_scheduled_transactions` | List all scheduled transactions |
| `create_scheduled_transaction` | Create a scheduled transaction |
| `get_scheduled_transaction_by_id` | Get a single scheduled transaction |
| `update_scheduled_transaction` | Update a scheduled transaction |
| `delete_scheduled_transaction` | Delete a scheduled transaction |

### Months
| Tool | Description |
|------|-------------|
| `get_budget_months` | List all budget months |
| `get_budget_month` | Get a single budget month |

### Money Movements
| Tool | Description |
|------|-------------|
| `get_money_movements` | List all money movements |
| `get_money_movements_by_month` | List money movements for a month |
| `get_money_movement_groups` | List all money movement groups |
| `get_money_movement_groups_by_month` | List money movement groups for a month |

## Key Concepts

- **budget_id**: Use a budget's UUID, or `"last-used"` to reference your most recently accessed budget.
- **Milliunits**: All amounts are in milliunits format where `1000 = $1.00`. For example, `$50.00` is `50000` and `-$25.50` is `-25500`.
- **Delta requests**: Many list endpoints accept `last_knowledge_of_server` to only fetch changes since your last request — useful for efficient syncing.

## License

MIT
