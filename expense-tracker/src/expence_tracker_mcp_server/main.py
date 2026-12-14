from fastmcp import FastMCP
import os
import sqlite3
import math

DB_PATH = os.path.join(os.path.dirname(__file__), "expenses.db")
CATEGORIES_PATH = os.path.join(os.path.dirname(__file__), "categories.json")
mcp = FastMCP("ExpenseTracker")

def init_db():
    with sqlite3.connect(DB_PATH) as c:
        c.execute("""
            CREATE TABLE IF NOT EXISTS expenses(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                subcategory TEXT DEFAULT '',
                note TEXT DEFAULT ''
            )
        """)
        c.execute("""
            CREATE TABLE IF NOT EXISTS credits(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                note TEXT DEFAULT ''
            )
        """)

init_db()

@mcp.tool()
def add_expense(date, amount, category, subcategory="", note=""):
    '''Add a new expense entry to the database.'''
    with sqlite3.connect(DB_PATH) as c:
        cur = c.execute(
            "INSERT INTO expenses(date, amount, category, subcategory, note) VALUES (?,?,?,?,?)",
            (date, amount, category, subcategory, note)
        )
        return {"status": "ok", "id": cur.lastrowid}

@mcp.tool()
def edit_expense(
    expense_id: int,
    date: str | None = None,
    amount: float | None = None,
    category: str | None = None,
    subcategory: str | None = None,
    note: str | None = None,
):
    """Edit an expense by ID. Omitted or null fields stay unchanged.

    Use an empty string to clear the subcategory or note.
    """
    updates = {
        field: value
        for field, value in {
            "date": date,
            "amount": amount,
            "category": category,
            "subcategory": subcategory,
            "note": note,
        }.items()
        if value is not None
    }
    if not updates:
        return {"status": "error", "message": "Provide at least one field to update."}

    # Column names come only from the fixed field names above.
    assignments = ", ".join(f"{field} = ?" for field in updates)
    with sqlite3.connect(DB_PATH) as c:
        cur = c.execute(
            f"UPDATE expenses SET {assignments} WHERE id = ?",
            [*updates.values(), expense_id],
        )
        if cur.rowcount == 0:
            return {"status": "error", "message": f"Expense {expense_id} not found."}
        return {"status": "ok", "id": expense_id}


@mcp.tool(annotations={"destructiveHint": True})
def delete_expense(expense_id: int):
    """Permanently delete a single expense by its ID from list_expenses."""
    with sqlite3.connect(DB_PATH) as c:
        cur = c.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
        if cur.rowcount == 0:
            return {"status": "error", "message": f"Expense {expense_id} not found."}
        return {"status": "ok", "id": expense_id}


@mcp.tool()
def add_credit(date: str, amount: float, category: str, note: str = ""):
    """Record money received, such as salary or a refund, separately from expenses.

    Use a YYYY-MM-DD date and a positive amount. Credits do not change expense totals.
    """
    if not math.isfinite(amount) or amount <= 0:
        return {"status": "error", "message": "Credit amount must be a positive finite number."}
    with sqlite3.connect(DB_PATH) as c:
        cur = c.execute(
            "INSERT INTO credits(date, amount, category, note) VALUES (?,?,?,?)",
            (date, amount, category, note),
        )
        return {"status": "ok", "id": cur.lastrowid}


@mcp.tool()
def list_credits(start_date: str, end_date: str):
    """List money received within an inclusive YYYY-MM-DD date range.

    Credit IDs are separate from expense IDs; do not use them with expense tools.
    """
    with sqlite3.connect(DB_PATH) as c:
        cur = c.execute(
            """
            SELECT id, date, amount, category, note
            FROM credits
            WHERE date BETWEEN ? AND ?
            ORDER BY id ASC
            """,
            (start_date, end_date),
        )
        cols = [d[0] for d in cur.description]
        return [dict(zip(cols, row)) for row in cur.fetchall()]


@mcp.tool()
def list_expenses(start_date, end_date):
    '''List expense entries within an inclusive date range.'''
    with sqlite3.connect(DB_PATH) as c:
        cur = c.execute(
            """
            SELECT id, date, amount, category, subcategory, note
            FROM expenses
            WHERE date BETWEEN ? AND ?
            ORDER BY id ASC
            """,
            (start_date, end_date)
        )
        cols = [d[0] for d in cur.description]
        return [dict(zip(cols, r)) for r in cur.fetchall()]

@mcp.tool()
def summarize(start_date, end_date, category=None):
    '''Summarize expenses by category within an inclusive date range.'''
    with sqlite3.connect(DB_PATH) as c:
        query = (
            """
            SELECT category, SUM(amount) AS total_amount
            FROM expenses
            WHERE date BETWEEN ? AND ?
            """
        )
        params = [start_date, end_date]

        if category:
            query += " AND category = ?"
            params.append(category)

        query += " GROUP BY category ORDER BY category ASC"

        cur = c.execute(query, params)
        cols = [d[0] for d in cur.description]
        return [dict(zip(cols, r)) for r in cur.fetchall()]

@mcp.resource("expense://categories", mime_type="application/json")
def categories():
    # Read fresh each time so you can edit the file without restarting
    with open(CATEGORIES_PATH, "r", encoding="utf-8") as f:
        return f.read()


def main():
    mcp.run()


if __name__ == "__main__":
    main()
