"""Summary / reporting operations."""
from datetime import datetime, timedelta

def monthly_summary(db, year, month):
    start_date = f"{year}-{month:02d}-01"
    end_date = (datetime(year, month, 1) + timedelta(days=31)).replace(day=1).strftime('%Y-%m-%d')
    query = 'SELECT category, SUM(amount) FROM expenses WHERE date >= ? AND date < ? GROUP BY category'
    cursor = db.conn.execute(query, (start_date, end_date))
    rows = cursor.fetchall()
    if not rows:
        print(f"No expenses for {year}-{month:02d}.")
        return
    print(f"Monthly Summary for {year}-{month:02d}:")
    total = 0
    for row in rows:
        print(f"{row[0]}: ${row[1]:.2f}")
        total += row[1]
    print(f"Total: ${total:.2f}")
