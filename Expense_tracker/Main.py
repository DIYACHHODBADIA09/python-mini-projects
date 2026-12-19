import json
import csv
from pathlib import Path
from datetime import date

BASE = Path(__file__).parent
JSON_FILE = BASE / "expenses.json"
CSV_FILE = BASE / "expenses.csv"

SAMPLE_EXPENSES = [
    {"id": 1, "amount": 50.00, "category" : "Food", "description": "Lunch", "date": "2026-12-16"},
    {"id": 2, "amount": 10.26, "category" : "Book", "description": "Novel", "date": "2026-12-02"},
    {"id": 3, "amount": 55.66, "category" : "Shopping", "description": "Mall", "date": "2026-12-05"},
    {"id": 4, "amount": 85.14, "category" : "Shopping", "description": "Grocery", "date": "2026-12-07"},
    {"id": 5, "amount": 75.00, "category" : "Food", "description": "Dinner", "date": "2026-12-09"},
    {"id": 6, "amount": 78.00, "category" : "Book", "description": "Novel", "date": "2026-12-07"},
    {"id": 7, "amount": 85.20, "category" : "Shopping", "description": "Store", "date": "2026-12-02"},
    {"id": 8, "amount": 33.44, "category" : "Food", "description": "Lunch", "date": "2026-12-12"},
]

def load_expenses():
    """Read expenses.json into a liast. Return [] if missing or broken."""
    try:
        with open(JSON_FILE,"r") as file:
            return json.load(file)
    except FileNotFoundError:
        return[]
    except json.JSONDecodeError:
        print("Warning: expenses.json is empty or damaged. Starting fresh.")
        return[]

def save_expenses(expenses):
    """Write the whole list to expenses.json."""
    with open(JSON_FILE, "w") as file:
        json.dump(expenses,file, indent=4)


def get_next_id(expenses):
    """Next unused id(safe even after deleting)"""
    if not expenses: #list is empty(no expenses yet)
        return 1 #so the first id is 1
    return max(expense["id"] for expense in expenses) + 1


def add_expense(expenses):
    try:
        amount = float(input("Enter The Amount: "))
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return
    if amount <= 0:
        print("Amount must be greater than 0")
        return
    
    #category+decsription

    category = input("Enter The Category(Food, Travel, Shopping..):  ").strip().title()
    description = input("Enter a Description: ").strip()
    if category == "":
        print("Category cannot be empty.")
        return

    #date(press enter for today)
    date_text = input("Enter date YYYY-MM-DD(Press Enter For Today): ").strip()
    if date_text == "":
        date_text = date.today().isoformat()
    else:
        try:
            date.fromisoformat(date_text)
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD, e.g. 2026-12-16.")
            return

    expense = {
        "id": get_next_id(expenses),
        "amount": amount,
        "category": category,
        "description": description,
        "date": date_text,
    }
    expenses.append(expense)
    save_expenses(expenses)
    print("Expense added, Thank You! ")

    #-----2 view all -----------

def print_table(expense_list):
    print(f"\n{'ID':<5}{'Date':<13}{'Category':<14}{'Description':<20}{'Amount':>10}")
    print("-" * 62)
    for expense in expense_list:
        print(
            f"{expense['id']:<5}{expense['date']:<13}{expense['category']:<14}"
            f"{expense['description']:<20}{expense['amount']:>10.2f}"
        )

def view_expenses(expenses):
    if not expenses:
        print("No expenses yet.")
        return
    print_table(expenses)

#----------3. search by category -------
def search_by_category(expenses):
    category = input("Enter category to search. ").strip().lower()
    matches = [e for e in expenses if e["category"].lower() == category]
    if not matches:
        print("No expenses found in that category.")
        return
    print_table(matches)
    print(f"\nTotal for this category: {sum(e['amount'] for e in matches):.2f}")

#----------4. Total -------------
def total_expenses(expenses):
    total = 0
    for expense in expenses:
        total += expense["amount"]
    print(f"\nTotal expenses:{total:.2f}")

#----------5 Monthly summary -------
def monthly_summary(expenses):
    if not expenses:
        print("No expenses yet.")
        return
    totals = {}
    for expense in expenses:
        month = expense["date"][:7]
        totals[month] = totals.get(month, 0) + expense["amount"] 

    print("\n--- Monthly Expense Summary ---")
    for month in sorted(totals):
        print(f"{month}: {totals[month]:.2f}")

# -----------6 Category-wisw report ----------
def category_report(expenses):
    if not expenses:
        print("No expenses yet.")
        return
    totals={}
    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category,0) + expense["amount"]

    grand_total= sum(totals.values())
    print("\n ---- Category-wise Report ----")

    for category, amount in sorted(totals.items(), key=lambda item: item[1], reverse =True):
        percent = amount / grand_total * 100
        print(f"{category:<14}{amount:>10.2f} ({percent:.1f}%)")

    print("-"*36)
    print(f"{'Total':<14}{grand_total:>10.2f}")

#------------7 Delete ---------
def delete_expense(expenses):
    if not expenses:
        print("No expenses to delete.")
        return

    print_table(expenses)     

    try:
        expense_id = int(input("\nEnter the ID to delete: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return

    for expense in expenses:
        if expense["id"] == expense_id:
            sure = input(f"Delete '{expense['description']}' ({expense['amount']:.2f})? (y/n): ").lower()
            if sure == "y":
                expenses.remove(expense)
                save_expenses(expenses)
                print("Expense deleted.")
            else:
                print("Cancelled.")
            return
    print("No expense found with that ID.")


#------------8 Export to CSV ----------
def export_to_csv(expenses):
    if not expenses:
        print("Nothing to export.")
        return
    fieldnames = ["id","amount","category","description","date"]
    with open(CSV_FILE,"w", newline="")as file:
        writer = csv.DictWriter(file,fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(expenses)
    print(f"Exported to {CSV_FILE.name}")


#------------Menu -----------
def show_menu():
    print("\n ============ EXPENSE TRACKER ===========\n")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Search by Category")
    print("4. Calculate Total Expenses")
    print("5. Monthly Expense Summary")
    print("6. Category-wise Report")
    print("7. Delete Expense")
    print("8. Export to CSV")
    print("9. Exit")



def main():
    expenses = load_expenses() # load once at the start
    
    while True:
        expenses = SAMPLE_EXPENSES.copy()
        save_expenses(expenses)



def main():
    expenses = load_expenses()  # Define expenses here

    while True:
        show_menu()
        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            search_by_category(expenses)

        elif choice == "4":
            total_expenses(expenses)

        elif choice == "5":
            monthly_summary(expenses)

        elif choice == "6":
            category_report(expenses)

        elif choice == "7":
            delete_expense(expenses)

        elif choice == "8":
            export_to_csv(expenses)

        elif choice == "9":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()