import csv 

with open('points.csv',encoding='utf-8',) as file:
    reader = csv.DictReader(file)
    total = 0
    for row in reader:
        total += int(row['points'])
print(total)