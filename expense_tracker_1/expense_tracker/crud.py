"""Create, read, update, delete operations on expenses."""
from datetime import datetime


def add_expense(db, description, amount, category):
    description = (description or '').strip()
    category = (category or '').strip()

    if amount <= 0:
        print("Error: Amount must be positive.")
        return
    if not description:
        print("Error: Description cannot be empty.")
        return
    if not category:
        print("Error: Category cannot be empty.")
        return

    date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    query = 'INSERT INTO expenses (date, description, amount, category) VALUES (?, ?, ?, ?)'
    db.conn.execute(query, (date, description, amount, category))
    db.conn.commit()
    print(f"Added expense: {description} - ${amount:.2f} ({category})")


def view_expenses(db, filter_by=None, start_date=None, end_date=None):
    query = 'SELECT id, date, description, amount, category FROM expenses WHERE 1=1'
    params = []
    if filter_by:
        query += ' AND category = ?'
        params.append(filter_by)
    if start_date:
        # Compare only the date portion so a plain YYYY-MM-DD start_date
        # correctly includes expenses logged at any time that day.
        query += ' AND date(date) >= date(?)'
        params.append(start_date)
    if end_date:
        # BUG FIX: previously compared the full 'YYYY-MM-DD HH:MM:SS'
        # timestamp against a plain 'YYYY-MM-DD' end_date. Since
        # '2024-01-15' < '2024-01-15 10:30:00' is True in string
        # comparison, almost every expense logged ON the end date
        # (anything after midnight) was silently excluded. Comparing
        # date(date) <= date(end_date) fixes this.
        query += ' AND date(date) <= date(?)'
        params.append(end_date)
    query += ' ORDER BY date DESC'

    cursor = db.conn.execute(query, params)
    rows = cursor.fetchall()
    if not rows:
        print("No expenses found matching the criteria.")
        return
    print("ID | Date                | Description          | Amount   | Category")
    print("-" * 70)
    for row in rows:
        print(f"{row[0]:<2} | {row[1]:<19} | {row[2]:<20} | ${row[3]:<7.2f} | {row[4]}")
    total = sum(row[3] for row in rows)
    print(f"\nTotal: ${total:.2f}")


def edit_expense(db, expense_id, new_description=None, new_amount=None, new_category=None):
    cursor = db.conn.execute(
        'SELECT description, amount, category FROM expenses WHERE id = ?', (expense_id,)
    )
    row = cursor.fetchone()
    if not row:
        print("Error: Expense ID not found.")
        return
    desc, amt, cat = row

    if new_description:
        desc = new_description
    if new_amount is not None:
        # BUG FIX: original check `if new_amount and new_amount > 0` meant
        # entering 0 silently did nothing (0 is falsy) instead of giving
        # the same "must be positive" feedback as add_expense.
        if new_amount > 0:
            amt = new_amount
        else:
            print("Warning: new amount must be positive; keeping previous amount.")
    if new_category:
        cat = new_category

    query = 'UPDATE expenses SET description = ?, amount = ?, category = ? WHERE id = ?'
    db.conn.execute(query, (desc, amt, cat, expense_id))
    db.conn.commit()
    print(f"Updated expense ID {expense_id}.")


def delete_expense(db, expense_id):
    cursor = db.conn.execute('DELETE FROM expenses WHERE id = ?', (expense_id,))
    if cursor.rowcount == 0:
        print("Error: Expense ID not found.")
    else:
        db.conn.commit()
        print(f"Deleted expense ID {expense_id}.")
