import json
with open('data.json', 'w', encoding='utf-8') as file:
    json.dump({'points': 4 }, file)
with open('data.json', 'w', encoding='utf-8') as file:
    json.dump({'points': 9 }, file)
with open('data.json', 'r', encoding='utf-8') as file:
    data = json.load(file)
print(data['points'])