# Expense tracker MCP server

A FastMCP server for tracking expenses and money received using a local SQLite database.

## Setup

Install Python 3.14 or newer and uv, then run from this folder:

```bash
uv sync
```

## Run

```bash
uv run fastmcp run src/expence_tracker_mcp_server/main.py
```

To test with MCP Inspector (requires Node.js and npm):

```bash
uv run fastmcp dev inspector src/expence_tracker_mcp_server/main.py --no-reload
```

Select STDIO in Inspector and connect.

## Claude Desktop

Add an entry under `mcpServers` in your Claude Desktop configuration. Replace `/absolute/path/to/MCP` with your checkout path:

```json
{
  "mcpServers": {
    "ExpenseTracker": {
      "command": "/absolute/path/to/MCP/expense-tracker/.venv/bin/python",
      "args": ["/absolute/path/to/MCP/expense-tracker/src/expence_tracker_mcp_server/main.py"]
    }
  }
}
```

Run `uv sync` first, then fully quit and reopen Claude Desktop after changing its configuration. The example uses macOS/Linux paths.

## Tools

| Tool | Purpose |
| --- | --- |
| `add_expense` | Record an expense. |
| `edit_expense` | Update an expense by ID, preserving omitted fields. |
| `delete_expense` | Permanently delete an expense by ID. |
| `list_expenses` | List expenses within an inclusive date range. |
| `summarize` | Total expenses by category within a date range. |
| `add_credit` | Record money received, such as salary or a refund. |
| `list_credits` | List credits within an inclusive date range. |

Use dates in `YYYY-MM-DD` format. Credits have separate IDs and do not change expense totals.

The `expense://categories` resource provides available expense categories.

## Local data

The server creates `src/expence_tracker_mcp_server/expenses.db` on startup. This database contains your personal records and is excluded from Git, along with virtual environments and environment files.
