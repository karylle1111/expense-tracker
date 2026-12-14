# Project: Expense Tracker | Installment 6: Every Job a Function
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
    print("Made by: Karylle Maboloc  |  Installment 6")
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


def add_expense(expenses):
    """Prompt for an expense, append it to expenses, and print its size message."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expenses.append({"item": item, "amount": amount, "category": category})
    print(size_message(amount))


def show_expenses(expenses):
    """Print all stored expenses numbered or a message if empty."""
    if len(expenses) == 0:
        print("No expenses yet.")
    else:
        for i, exp in enumerate(expenses, start=1):
            print(f" {i}. {exp['item']} ({exp['category']}):\t${exp['amount']}")


def show_total(expenses, tax_percent, budget):
    """Calculate and print count, subtotal, tax, grand total, and budget verdict."""
    count = len(expenses)
    subtotal = sum(exp["amount"] for exp in expenses)
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    over_budget = total > budget

    print("Expenses:\t", count, sep="")
    print("Subtotal:\t$", subtotal, sep="")
    print("Tax (", tax_percent, "%):\t$", tax, sep="")
    print("Grand total:\t$", total, sep="")

    if over_budget:
        print("Over budget by $", total - budget, "!", sep="")
    elif total > (budget * 0.9):
        print("Careful: only $", budget - total, " left.", sep="")
    else:
        print("Within budget. $", budget - total, " left.", sep="")


def main():
    """Run the expense tracker menu loop."""
    print_banner()
    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print("Welcome, " + name + "!")

    expenses = []

    while True:
        print_menu()
        choice = input("Choose 1-4: ")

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