with open("log.txt", "a", encoding="utf-8") as file:
    file.write("Third entry\n")
with open('log.txt', 'r', encoding='utf-8') as file:
    print(file.read())