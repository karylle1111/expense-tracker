# Project: Expense Tracker | Installment 7: Remembers and Never Crashes
# Author: Maboloc, Karylle B.


def print_banner():
    """Print the tracker banner."""
    print("=" * 40)
    print("            EXPENSE TRACKER        ")
    print("        Know where your money goes.")
    print("=" * 40)
    print()


def print_menu():
    """Print the main menu options."""
    print()
    print("MAIN MENU")
    print("[1] Add an expense")
    print("[2] View all expenses")
    print("[3] Show total spent")
    print("[4] Exit")


def print_footer(name):
    """Print the closing sign-off footer."""
    print("-" * 40)
    print("Made by: Karylle Maboloc  |  Installment 7")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax amount for the subtotal."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return the expense size message."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def ask_number(prompt):
    """Ask until the user types a number and return it as a float."""
    while True:
        raw = input(prompt)
        try:
            return float(raw)
        except ValueError:
            print("Please enter a number, e.g. 4.50")


def load_expenses():
    """Load saved expenses from expenses.csv if it exists and return the list."""
    expenses = []
    try:
        with open("expenses.csv", "r") as f:
            for line in f:
                cleaned = line.strip()
                if not cleaned:
                    continue
                parts = cleaned.split(",")
                item = parts[0].strip().replace(",", "")
                amount = float(parts[1].strip())
                category = parts[2].strip().lower()
                expenses.append({"item": item, "amount": amount, "category": category})
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses


def save_expenses(expenses):
    """Rewrite expenses.csv with the current list of expenses."""
    with open("expenses.csv", "w") as f:
        for exp in expenses:
            f.write(f"{exp['item']},{exp['amount']},{exp['category']}\n")


def add_expense(expenses):
    """Prompt for an expense, append it, save to CSV, and print its size message."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()
    expenses.append({"item": item, "amount": amount, "category": category})
    save_expenses(expenses)
    print(size_message(amount))


def show_expenses(expenses):
    """Print all stored expenses numbered or a message if empty."""
    if len(expenses) == 0:
        print("No expenses yet.")
    else:
        for i, exp in enumerate(expenses, start=1):
            print(f" {i}. {exp['item']} ({exp['category']}):\t${exp['amount']:.2f}")


def show_total(expenses, tax_percent, budget):
    """Calculate and print count, totals, and budget verdict formatted to two decimals."""
    count = len(expenses)
    subtotal = sum(exp["amount"] for exp in expenses)
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    over_budget = total > budget

    print("Expenses:\t", count, sep="")
    print(f"Subtotal:\t${subtotal:.2f}")
    print(f"Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"Grand total:\t${total:.2f}")

    if over_budget:
        print(f"Over budget by ${total - budget:.2f}!")
    elif total > (budget * 0.9):
        print(f"Careful: only ${budget - total:.2f} left.")
    else:
        print(f"Within budget. ${budget - total:.2f} left.")


def main():
    """Run the expense tracker program."""
    print_banner()
    expenses = load_expenses()
    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print("Welcome, " + name + "!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print("Goodbye, " + name + "!")
            print_footer(name)
            break
        else:
            print("Please choose 1, 2, 3 or 4.")


main()