# MCP servers

A collection of Model Context Protocol servers. Each server lives in its own folder with its own dependencies and setup instructions.

| Server | Description |
| --- | --- |
| [Expense tracker](expense-tracker/) | Track expenses and credits in a local SQLite database. |
| [Expense tracker HTTP](expense-tracker-http/) | HTTP MCP server to add, list, and summarize expenses. |

To add another MCP server, create a new sibling folder beside `expense-tracker/` and include its source, dependency configuration, and README.
