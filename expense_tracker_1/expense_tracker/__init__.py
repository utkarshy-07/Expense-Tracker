"""Expense Tracker package.

Split into focused modules:
    database.py       - Database connection & schema
    crud.py            - add / view / edit / delete expenses
    summary.py         - monthly summary reporting
    export.py          - CSV export
    visualization.py   - pie / bar / line charts
    cli.py             - interactive menu (entry point)

`ExpenseTracker` below is a thin facade kept for backward compatibility
with code that used the original single-class API.
"""
from . import crud, summary, export, visualization
from .database import Database


class ExpenseTracker:
    """Convenience wrapper matching the original class-based API."""

    def __init__(self, db_name='expenses.db'):
        self.db = Database(db_name)

    def add_expense(self, description, amount, category):
        return crud.add_expense(self.db, description, amount, category)

    def view_expenses(self, filter_by=None, start_date=None, end_date=None):
        return crud.view_expenses(self.db, filter_by, start_date, end_date)

    def edit_expense(self, expense_id, new_description=None, new_amount=None, new_category=None):
        return crud.edit_expense(self.db, expense_id, new_description, new_amount, new_category)

    def delete_expense(self, expense_id):
        return crud.delete_expense(self.db, expense_id)

    def monthly_summary(self, year, month):
        return summary.monthly_summary(self.db, year, month)

    def export_to_csv(self, filename='expenses.csv'):
        return export.export_to_csv(self.db, filename)

    def plot_category_pie(self):
        return visualization.plot_category_pie(self.db)

    def plot_monthly_bar(self, year):
        return visualization.plot_monthly_bar(self.db, year)

    def plot_time_series(self, days=30):
        return visualization.plot_time_series(self.db, days)

    def close(self):
        self.db.close()
