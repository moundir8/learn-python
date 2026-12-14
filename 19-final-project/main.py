def total(expenses):
    return sum(expenses)


def load(path):
    try:
        with open(path, encoding="utf-8") as file:
            result = []
            for line in file:
                if line.strip():
                    result.append(int(line.strip()))
            return result
    except FileNotFoundError:
        return []


def save(path, expenses):
    with open(path, "w", encoding="utf-8") as file:
        for amount in expenses:
            file.write(str(amount) + "\n")


expenses = load("expenses.txt")

while True:
    choice = int(input('1 add, 2 total, 0 exit: '))
    if choice == 1:
        amount = int(input('Cents: '))
        expenses.append(amount)
        save("expenses.txt", expenses)
    elif choice == 2:
        print(total(expenses))
    elif choice == 0:
        break