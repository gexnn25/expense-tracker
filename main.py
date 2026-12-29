import json


def ask_expenses(exp):
    while True:
        expense = {}
        name = (input("Введи название (пустой Enter — закончить): ")).strip()
        if name == "":
            break
        expense["category"] = (input("введите категорию (другое - пустой Enter): ").strip()) or "другое"
        
        expense["name"] = name
        expense["price"] = ask_price()
        exp.append(expense)
    return exp


def get_price(item):
    return item["price"]


def print_report(exp):
    if not exp:
        print("трат не было")
        return
    for operation in exp:
        print(
            f"{operation['name']} ({operation.get('category','другое')}): {operation['price']}"
        )
    print(f"всего потрачено: {get_total(exp)}")
    top = max(exp, key=get_price)
    print(f"Самая дорогая трата: {top['name']} — {top['price']}")
    cheapest = min(exp, key=get_price)
    print(f"Самая дешевая трата: {cheapest['name']} — {cheapest['price']}")
    print("По категориям: ")
    tot = sorted(totals_by_category(exp).items(), key=get_sum, reverse=True)
    for number, (category, totals) in enumerate(tot, start=1):
        print(f"{number}. {category}: {totals}")


def get_total(exp):
    return sum(p["price"] for p in exp)


def get_sum(pair):
    return pair[1]


def ask_price():
    while True:
        try:
            price = int(input("введи цену "))
            if price <= 0:
                raise ValueError
            return price
        except ValueError:
            print("введите корректную цену")


def load_expenses():
    try:
        with open("expenses.json", "r", encoding="utf-8") as f:
            text = json.load(f)
            return text
    except FileNotFoundError:
        return []


def save_expenses(exp):
    with open("expenses.json", "w", encoding="utf-8") as f:
        json.dump(exp, f, ensure_ascii=False, indent=2)


def ask_num(z=999999):
    while True:
        try:
            choice = int(input("номер траты (отменить действие - 0): "))
            if 0 <= choice <= z:
                return choice
        except ValueError:
            pass
        print("выберите корректную команду")


def delete(exp):
    if not exp:
        print("список пуст")
    else:
        for num, expense in enumerate(exp, start=1):
            print(f"{num}. {expense['name']} : {expense['price']}")
        el = ask_num(len(exp))
        if el==0:
            return
        exp.pop(el - 1)


def main():
    while True:
        print(
            "1 — добавить траты \n2 — показать отчёт  \n3 — удалить трату   \n0 — выход"
        )
        choice = input("Ваш выбор: ")
        if choice == "0":
            break
        elif choice == "1":
            ask_expenses(expenses)
        elif choice == "2":
            print_report(expenses)
        elif choice == "3":
            delete(expenses)

        else:
            print("нет такой команды")
        save_expenses(expenses)


def totals_by_category(exp):
    total = {}
    for operation in exp:
        category = operation.get("category", "другое")
        total[category] = total.get(category, 0) + operation["price"]
    return total


expenses = load_expenses()
main()
