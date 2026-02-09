import json


try:
    with open("products.json", "r", encoding="utf-8") as file:
        products = json.load(file)
except FileNotFoundError:
    products = []  # Если файла нет, создаем пустой список

category_names = [
    product["name"]
    for product in products
    if product.get("category") == "сладости"
]
 
print("Товары категории 'сладости' из файла:")
for name in category_names:
    print("-", name)


new_product = {
    "id": 1,
    "name": "бисалтан",
    "price": 67,
    "category": "human",
    "in_stock": True
}

extra_products = [
    {
        "id": 2,
        "name": "черный шорколад",
        "price": 5000,
        "category": "сладости",
        "in_stock": True
    },
    {
        "id": 3,
        "name": "планшет",
        "price": 2000,
        "category": "электрика",
        "in_stock": True
    }
]

# 4. Добавляем их в общий список
products.extend(extra_products)
products.append(new_product)

# 5. Ищем товар с id=1 и меняем его+40
search_id = 1 
for product in products:
    if product["id"] == search_id:
        product["in_stock"] = False
        product["price"] *= 0.9
        break

# 6. Сохраняем результат в НОВЫЙ файл
with open("updated_products.json", "w", encoding="utf-8") as file:
    json.dump(products, file, ensure_ascii=False, indent=4)

print("\nГотово! Данные обновлены и сохранены в файл 'updated_products.json'.")