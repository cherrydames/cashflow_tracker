import datetime as dt
import csv
import os


def load_expense():
    if not os.path.exists("balance.csv"):
        return []

    loaded = []
    with open("balance.csv", mode="r") as file:
        reader = csv.reader(file)
        for row in reader:
            if len(row) == 0:
                continue

            loaded.append({
                "date": row[0],
                "amount": row[1],
                "category": row[2],
                "item": row[3] if len(row) > 3 else ""
            })
    return loaded


expenses = []

expenses = load_expense()
print(f"Loaded {len(expenses)} expense from last time.")


def head():
    print("\n"+55*"-")
    print(f"\n{"MY CASHFLOW 1.0":^53}\n")
    print(55*"-")


def dates():
    date = int(input("Insert date (1-31)\t: "))
    month = int(input("Insert month (1-12)\t: "))
    year = int(input("Insert year (YYYY)\t: "))
    return dt.date(year, month, date).strftime("%A, %B, %d, %Y")


def balance_input():
    print("\n"+55*"-")
    last_balance = int(input("Your last balance\t\t: "))
    new_balance = int(input("New Balance to add or deduct\t: "))
    return last_balance, new_balance


def kinds():
    user_input = input("Input a category (food, drink, etc): ")
    category_list = user_input
    return category_list


def balance_addition(last_balance, new_balance):
    return last_balance + new_balance


def balance_minus(last_balance, new_balance):
    return last_balance - new_balance


def final_display(message, amount, date_user):
    print("\n"+43*"-", (message), (amount))
    print(f"This input received on {date_user}")


while True:
    head()
    DATE = dates()
    LAST, NEW = balance_input()
    ADDITION = balance_addition(LAST, NEW)
    MINUS = balance_minus(LAST, NEW)
    ITEM = kinds()
    option = input("Input (+) or (-) to calculate\t: ")
    if option == "+":
        balance_addition(LAST, NEW)
        final_add = final_display("Total", ADDITION, DATE)
    elif option == "-":
        balance_minus(LAST, NEW)
        final_min = final_display("Total", MINUS, DATE)
    else:
        "Try again..."
    is_continue = input("Would you like to recaculate (y/n)? ")
    if is_continue == "n":
        break

with open("balance.csv", "a", newline="") as file:
    writer = csv.writer(file)
    if option == "+":
        option = "inflow"
        writer.writerow([DATE, ADDITION, option, ITEM])
    else:
        option == "-"
        option = "outflow"
        writer.writerow([DATE, MINUS, option, ITEM])
with open("balance.csv") as file:
    for r in csv.reader(file):
        print(r)
