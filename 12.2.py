import json

with open('products.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print("=== Текущие продукты ===\n")
for product in data['products']:
    print(f"Название: {product['name']}")
    print(f"Цена: {product['price']}")
    print(f"Вес: {product['weight']}")
    if product['available']:
        print("В наличии")
    else:
        print("Нет в наличии!")
    print()

print("=== Добавление нового продукта ===\n")
name = input("Введите название продукта: ")
price = int(input("Введите цену: "))
weight = int(input("Введите вес: "))
available_input = input("Продукт в наличии? (да/нет): ").lower()

if available_input == 'да':
    available = True
else:
    available = False

new_product = {
    "name": name,
    "price": price,
    "available": available,
    "weight": weight
}

data['products'].append(new_product)

with open('products.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("\n=== Итоговый список продуктов ===\n")
for product in data['products']:
    print(f"Название: {product['name']}")
    print(f"Цена: {product['price']}")
    print(f"Вес: {product['weight']}")
    if product['available']:
        print("В наличии")
    else:
        print("Нет в наличии!")
    print()