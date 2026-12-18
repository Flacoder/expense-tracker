# Personal Expense Tracker - Installment 6


def print_banner():
    """Print the program welcome banner."""
    print("========================================")
    print("       Personal Expense Tracker         ")
    print("========================================")


def print_menu():
    """Print the main menu options."""
    print("1. Add expense")
    print("2. View expenses")
    print("3. Show total")
    print("4. Quit")


def print_footer(name):
    """Print the program footer with the author's name."""
    print("----------------------------------------")
    print(f"Made by: {name}  |  Installment 6")
    print("========================================")


def calculate_tax(subtotal, tax_percent):
    """Return the tax amount for a subtotal and tax percentage."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return a size verdict message for an expense amount."""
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
    print(f"  {size_message(amount)}")


def show_expenses(expenses):
    """Print every stored expense numbered, or a message if none exist."""
    if not expenses:
        print("No expenses yet.")
        return
    for index, expense in enumerate(expenses, start=1):
        label = f"{index}. {expense['item']} ({expense['category']}):"
        print(f"  {label:<24}${expense['amount']}")


def show_total(expenses, tax_percent, budget):
    """Calculate and print count, subtotal, tax, total, and budget verdict."""
    count = len(expenses)
    subtotal = sum(expense["amount"] for expense in expenses)
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax

    print(f"Count: {count}")
    print(f"Subtotal: ${subtotal}")
    print(f"Tax: ${tax}")
    print(f"Total: ${total}")

    if total > budget:
        print(f"Over budget by ${total - budget}!")
    elif total > budget * 0.9:
        print(f"Careful: only ${budget - total} left.")
    else:
        print(f"Within budget. ${budget - total} left.")


def main():
    """Run the Installment 6 expense tracker program."""
    expenses = []
    print_banner()

    name = input("What is your name? ")
    budget = float(input("What is your budget? "))
    tax_percent = float(input("What is the tax percent? "))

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
            print(f"Goodbye, {name}!")
            print_footer("Charles Gian T. Quiocho")
            break
        else:
            print("Please choose 1, 2, 3 or 4.")


main()