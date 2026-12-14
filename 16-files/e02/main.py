with open("result.txt", "w", encoding="utf-8") as file:
    file.write("Result: 12\n")
with open("result.txt",'w', encoding="utf-8") as file:
    file.write('Result: 15\n')
with open('result.txt','r',encoding='utf-8') as file:
    print(file.read().strip())