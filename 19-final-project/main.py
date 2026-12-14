def total(expenses):
    return sum(expenses)


expenses = []

while True:
    choice = int(input('1 add, 2 total, 0 exit: '))
    if choice == 1:
        amount = int(input('Cents: '))
        expenses.append(amount)
    elif choice == 2:
        print(total(expenses))
    elif choice == 0:
        break