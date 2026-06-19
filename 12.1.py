import json

with open('products.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

for product in data['products']:
    print(f"Название: {product['name']}")
    print(f"Цена: {product['price']}")
    print(f"Вес: {product['weight']}")
    if product['available']:
        print(f"В наличии")
    else:
        print(f"Нет в наличии!")
    print()
