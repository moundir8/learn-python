with open("data/numbers.txt", encoding="utf-8") as file:
    numbers = file.read().splitlines()
print(int(numbers[0]) + int(numbers[1]))
# we can do it also with a for loop . 