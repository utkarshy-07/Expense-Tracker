"""Interactive command-line menu for the Expense Tracker."""
from .database import Database
from . import crud, summary, export, visualization


MENU = """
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
"""


def main():
    with Database() as db:
        while True:
            print(MENU)
            choice = input("Choose an option: ").strip()

            if choice == '1':
                desc = input("Description: ").strip()
                try:
                    amt = float(input("Amount: ").strip())
                except ValueError:
                    print("Invalid amount.")
                    continue
                cat = input("Category: ").strip()
                crud.add_expense(db, desc, amt, cat)

            elif choice == '2':
                crud.view_expenses(db)

            elif choice == '3':
                cat = input("Category: ").strip()
                crud.view_expenses(db, filter_by=cat)

            elif choice == '4':
                start = input("Start date (YYYY-MM-DD): ").strip()
                end = input("End date (YYYY-MM-DD): ").strip()
                crud.view_expenses(db, start_date=start, end_date=end)

            elif choice == '5':
                try:
                    eid = int(input("Expense ID: ").strip())
                except ValueError:
                    print("Invalid ID.")
                    continue
                desc = input("New description (leave blank to skip): ").strip() or None
                amt_str = input("New amount (leave blank to skip): ").strip()
                try:
                    amt = float(amt_str) if amt_str else None
                except ValueError:
                    print("Invalid amount.")
                    continue
                cat = input("New category (leave blank to skip): ").strip() or None
                crud.edit_expense(db, eid, desc, amt, cat)

            elif choice == '6':
                try:
                    eid = int(input("Expense ID: ").strip())
                except ValueError:
                    print("Invalid ID.")
                    continue
                crud.delete_expense(db, eid)

            elif choice == '7':
                try:
                    year = int(input("Year: ").strip())
                    month = int(input("Month (1-12): ").strip())
                    if not (1 <= month <= 12):
                        print("Invalid month.")
                        continue
                except ValueError:
                    print("Invalid year/month.")
                    continue
                summary.monthly_summary(db, year, month)

            elif choice == '8':
                filename = input("Filename (default: expenses.csv): ").strip() or 'expenses.csv'
                export.export_to_csv(db, filename)

            elif choice == '9':
                visualization.plot_category_pie(db)

            elif choice == '10':
                try:
                    year = int(input("Year for bar chart: ").strip())
                except ValueError:
                    print("Invalid year.")
                    continue
                visualization.plot_monthly_bar(db, year)

            elif choice == '11':
                try:
                    days_str = input("Number of days for time series (default 30): ").strip()
                    days = int(days_str) if days_str else 30
                except ValueError:
                    print("Invalid number.")
                    continue
                visualization.plot_time_series(db, days)

            elif choice == '12':
                print("Goodbye!")
                break

            else:
                print("Invalid choice.")


if __name__ == "__main__":
    main()
