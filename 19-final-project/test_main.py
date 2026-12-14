import main

assert main.amount('abc') is None
assert main.amount('-5') is None
assert main.amount('0') is None
assert main.amount('250') == 250
assert main.total([100, 250]) == 350
assert main.total([]) == 0

main.save("test_expenses.txt", [100, 250])
assert main.load("test_expenses.txt") == [100, 250]

print("OK")