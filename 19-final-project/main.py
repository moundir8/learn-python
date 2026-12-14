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


def amount(text):
    try:
        n = int(text)
        if n > 0:
            return n
    except ValueError:
        pass
    return None

if __name__ == "__main__":
    expenses = load("expenses.txt")

    while True:
        try:
            choice = int(input('1 add, 2 total, 0 exit: '))
        except ValueError:
            continue

        if choice == 1:
            cents = amount(input('Cents: '))
            if cents is None:
                print("Invalid amount")
            else:
                expenses.append(cents)
                save("expenses.txt", expenses)
        elif choice == 2:
            print(total(expenses))
        elif choice == 0:
            break
