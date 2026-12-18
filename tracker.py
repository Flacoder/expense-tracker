# Personal Expense Tracker - Installment 7


def print_banner():
    """Print the program welcome banner."""
    title = "       Personal Expense Tracker         "
    width = len(title)
    print("=" * width)
    print(title)
    print("=" * width)


def print_menu():
    """Print the main menu options."""
    print("1. Add expense")
    print("2. View expenses")
    print("3. Show total")
    print("4. Quit")


def print_footer(name):
    """Print the program footer with the author's name."""
    line = f"Made by: {name}  |  Installment 7"
    width = len(line)
    print("-" * width)
    print(line)
    print("=" * width)


def ask_number(prompt):
    """Ask the user for a number repeatedly until a valid float is entered."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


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


def load_expenses():
    """Load saved expenses from expenses.csv and return them as a list."""
    expenses = []
    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                item, amount, category = line.split(",")
                expenses.append({
                    "item": item,
                    "amount": float(amount),
                    "category": category
                })
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses


def save_expenses(expenses):
    """Rewrite expenses.csv with all current expense records."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            file.write(f"{expense['item']},{expense['amount']},{expense['category']}\n")


def add_expense(expenses):
    """Prompt for an expense, clean it, save it, and print its size message."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()
    expenses.append({"item": item, "amount": amount, "category": category})
    save_expenses(expenses)
    print(f"  {size_message(amount)}")


def show_expenses(expenses):
    """Print every stored expense numbered, or a message if none exist."""
    if not expenses:
        print("No expenses yet.")
        return
    for index, expense in enumerate(expenses, start=1):
        label = f"{index}. {expense['item']} ({expense['category']}):"
        print(f"  {label:<24}${expense['amount']:.2f}")


def show_total(expenses, tax_percent, budget):
    """Calculate and print count, subtotal, tax, total, and budget verdict."""
    count = len(expenses)
    subtotal = sum(expense["amount"] for expense in expenses)
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax

    print(f"Count: {count}")
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Tax: ${tax:.2f}")
    print(f"Total: ${total:.2f}")

    if total > budget:
        print(f"Over budget by ${total - budget:.2f}!")
    elif total > budget * 0.9:
        print(f"Careful: only ${budget - total:.2f} left.")
    else:
        print(f"Within budget. ${budget - total:.2f} left.")


def main():
    """Run the Installment 7 expense tracker program."""
    print_banner()
    expenses = load_expenses()

    name = input("What is your name? ").strip().title()
    budget = ask_number("What is your budget? ")
    tax_percent = ask_number("What is the tax percent? ")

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
            print(f"Goodbye, {name}!")
            print_footer("Charles Gian T. Quiocho")
            break
        else:
            print("Please choose 1, 2, 3 or 4.")


main()