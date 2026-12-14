# Expense tracker HTTP MCP server

A FastMCP server with tools to add, list, and summarize expenses stored in SQLite.

## Setup and run

Install Python 3.14 or newer and uv. From the repository root:

```bash
cd expense-tracker-http
uv sync
uv run test-remote-server
```

The MCP endpoint is `http://localhost:8000/mcp`. The server listens on `0.0.0.0:8000`.

## Development

Run MCP Inspector (requires Node.js and npm):

```bash
uv run fastmcp dev inspector src/test_remote_server/main.py
```

## Files and data

- Server: `src/test_remote_server/main.py`
- Categories: `src/test_remote_server/categories.json`
- Database: `expenses.db` in the operating system temporary directory. Temporary files may be cleaned up by the operating system.

Tools: `add_expense`, `list_expenses`, and `summarize`. Use dates in `YYYY-MM-DD` format.
The categories resource is `expense:///categories`.
