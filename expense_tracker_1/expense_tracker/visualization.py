"""Charting / visualization operations."""
from datetime import datetime, timedelta
import matplotlib.pyplot as plt


def plot_category_pie(db):
    query = 'SELECT category, SUM(amount) FROM expenses GROUP BY category'
    cursor = db.conn.execute(query)
    rows = cursor.fetchall()
    if not rows:
        print("No data to plot.")
        return
    categories, amounts = zip(*rows)
    plt.figure(figsize=(8, 6))
    plt.pie(amounts, labels=categories, autopct='%1.1f%%', startangle=140)
    plt.title('Expenses by Category')
    plt.axis('equal')
    plt.show()


def plot_monthly_bar(db, year):
    months = [f"{year}-{m:02d}" for m in range(1, 13)]
    amounts = []
    for month in months:
        start_date = f"{month}-01"
        end_date = (
            datetime(int(month.split('-')[0]), int(month.split('-')[1]), 1) + timedelta(days=31)
        ).replace(day=1).strftime('%Y-%m-%d')
        query = 'SELECT SUM(amount) FROM expenses WHERE date >= ? AND date < ?'
        cursor = db.conn.execute(query, (start_date, end_date))
        total = cursor.fetchone()[0] or 0
        amounts.append(total)
    plt.figure(figsize=(10, 6))
    plt.bar(months, amounts, color='skyblue')
    plt.title(f'Monthly Expenses for {year}')
    plt.xlabel('Month')
    plt.ylabel('Total Amount ($)')
    plt.xticks(rotation=45)
    plt.show()


def plot_time_series(db, days=30):
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)
    query = '''
        SELECT date(date) AS day, SUM(amount)
        FROM expenses
        WHERE date >= ?
        GROUP BY day
        ORDER BY day
    '''
    cursor = db.conn.execute(query, (start_date.strftime('%Y-%m-%d'),))
    rows = cursor.fetchall()
    if not rows:
        print("No data to plot.")
        return
    dates, amounts = zip(*rows)
    plt.figure(figsize=(10, 6))
    plt.plot(dates, amounts, marker='o', linestyle='-')
    plt.title(f'Expenses Over Last {days} Days')
    plt.xlabel('Date')
    plt.ylabel('Amount ($)')
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.show()
