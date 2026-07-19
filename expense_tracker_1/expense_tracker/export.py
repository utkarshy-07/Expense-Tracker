"""Export operations."""
import csv


def export_to_csv(db, filename='expenses.csv'):
    cursor = db.conn.execute('SELECT id, date, description, amount, category FROM expenses ORDER BY date DESC')
    rows = cursor.fetchall()
    with open(filename, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['ID', 'Date', 'Description', 'Amount', 'Category'])
        writer.writerows(rows)
    print(f"Exported to {filename}.")
