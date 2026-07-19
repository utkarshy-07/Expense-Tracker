# Expense Tracker

A simple command-line expense tracker backed by SQLite, with CSV export and
matplotlib visualizations. Originally a single script, now split into
focused modules for readability and easier testing.

## Features

- Add, view, edit, and delete expenses
- Filter expenses by category or date range
- Monthly summary by category
- Export all expenses to CSV
- Visualizations: category pie chart, monthly bar chart, time-series line chart

## Requirements

- Python 3.8+
- `matplotlib`

Install dependencies:

```bash
pip install matplotlib
```

## Project Structure

```
.
├── main.py                    # Entry point — run this
└── expense_tracker/
    ├── __init__.py            # ExpenseTracker facade (backward-compatible API)
    ├── database.py            # SQLite connection & schema setup
    ├── crud.py                # add / view / edit / delete expenses
    ├── summary.py             # Monthly summary reporting
    ├── export.py              # CSV export
    ├── visualization.py       # Pie / bar / line charts
    └── cli.py                 # Interactive menu (the app's entry logic)
```

Each file owns one responsibility, so you can extend or test a piece
(e.g. add a new chart type) without touching unrelated code.

## Usage

Run the interactive menu:

```bash
python main.py
```

You'll see:

```
Expense Tracker Menu:
1. Add Expense
2. View All Expenses
3. View Expenses by Category
4. View Expenses by Date Range
5. Edit Expense
6. Delete Expense
7. Monthly Summary
8. Export to CSV
9. Visualize Expenses by Category (Pie Chart)
10. Visualize Monthly Expenses (Bar Chart)
11. Visualize Expenses Over Time (Line Chart)
12. Exit
```

Data is stored in `expenses.db` (created automatically in the working
directory on first run).

## Using It as a Library

The original class-based API still works, via the `ExpenseTracker` facade:

```python
from expense_tracker import ExpenseTracker

tracker = ExpenseTracker(db_name='expenses.db')
tracker.add_expense('Coffee', 4.50, 'Food')
tracker.view_expenses()
tracker.monthly_summary(2026, 7)
tracker.close()
```

Or use the module-level functions directly for more control:

```python
from expense_tracker.database import Database
from expense_tracker import crud, summary, export, visualization

with Database('expenses.db') as db:
    crud.add_expense(db, 'Coffee', 4.50, 'Food')
    crud.view_expenses(db, start_date='2026-07-01', end_date='2026-07-31')
    summary.monthly_summary(db, 2026, 7)
    export.export_to_csv(db, 'expenses.csv')
    visualization.plot_category_pie(db)
```

## Notes on Fixes from the Original Version

- **Date-range filtering** (`view_expenses`) now compares dates using
  SQLite's `date()` function instead of raw string comparison, so an
  `end_date` of `2026-07-19` correctly includes all expenses logged that
  day (previously it excluded anything after midnight).
- **`plot_time_series`** now explicitly selects `date(date)` in the query
  so it matches what it groups by; the original selected the raw
  timestamp column while grouping by the day, which could produce
  inconsistent x-axis labels.
- **`edit_expense`** now prints a warning if you try to set a non-positive
  amount, instead of silently ignoring the update.
- **`add_expense`** now rejects empty description/category values.
