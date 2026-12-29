import json

FILE_NAME = "expenses.json"
DEFAULT_CATEGORY = "other"


def ask_expenses(expenses):
    while True:
        name = input("Enter name (empty Enter to finish): ").strip()
        if not name:
            break

        category = (
            input(f"Enter category ({DEFAULT_CATEGORY} - empty Enter): ").strip()
            or DEFAULT_CATEGORY
        )
        price = ask_price()

        expenses.append({
            "name": name,
            "category": category,
            "price": price,
        })
    return expenses


def get_total(expenses):
    return sum(item["price"] for item in expenses)


def totals_by_category(expenses):
    totals = {}
    for item in expenses:
        category = item.get("category", DEFAULT_CATEGORY)
        totals[category] = totals.get(category, 0) + item["price"]
    return totals


def print_report(expenses):
    if not expenses:
        print("No expenses yet.")
        return

    for item in expenses:
        category = item.get("category", DEFAULT_CATEGORY)
        print(f"{item['name']} ({category}): {item['price']}")

    print(f"Total spent: {get_total(expenses)}")

    top = max(expenses, key=lambda item: item["price"])
    cheapest = min(expenses, key=lambda item: item["price"])
    print(f"Most expensive: {top['name']} — {top['price']}")
    print(f"Cheapest: {cheapest['name']} — {cheapest['price']}")

    print("By category:")
    sorted_totals = sorted(
        totals_by_category(expenses).items(),
        key=lambda pair: pair[1],
        reverse=True,
    )
    for number, (category, total) in enumerate(sorted_totals, start=1):
        print(f"{number}. {category}: {total}")


def ask_price():
    while True:
        try:
            price = int(input("Enter price: "))
            if price > 0:
                return price
        except ValueError:
            pass
        print("Enter a valid price.")


def load_expenses():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_expenses(expenses):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(expenses, f, ensure_ascii=False, indent=2)


def ask_number(max_value):
    while True:
        try:
            choice = int(input("Expense number (0 to cancel): "))
            if 0 <= choice <= max_value:
                return choice
        except ValueError:
            pass
        print("Choose a valid number.")


def delete_expense(expenses):
    if not expenses:
        print("List is empty.")
        return

    for number, item in enumerate(expenses, start=1):
        print(f"{number}. {item['name']}: {item['price']}")

    choice = ask_number(len(expenses))
    if choice == 0:
        return
    expenses.pop(choice - 1)


def main():
    expenses = load_expenses()
    while True:
        print("1 — Add expenses\n2 — Show report\n3 — Delete expense\n0 — Exit")
        choice = input("Your choice: ").strip()

        if choice == "0":
            break
        if choice == "1":
            ask_expenses(expenses)
            save_expenses(expenses)
        elif choice == "2":
            print_report(expenses)
        elif choice == "3":
            delete_expense(expenses)
            save_expenses(expenses)
        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()