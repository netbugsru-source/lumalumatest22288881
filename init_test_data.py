"""Скрипт для создания тестовых данных"""
import asyncio
from bot.database import Database
from bot.config import DATABASE_PATH

async def init_test_data():
    """Создать тестовые данные для разработки"""
    db = Database(DATABASE_PATH)
    await db.init_db()
    
    print("Создание тестовых данных...")
    
    # Создаем материалы
    materials = [
        ("Ткань", "м", 100, 20),
        ("Пена", "кг", 50, 10),
        ("Фурнитура", "шт", 200, 50),
        ("Дерево", "м", 30, 5),
        ("Клей", "л", 20, 5),
    ]
    
    material_ids = []
    for name, unit, quantity, min_qty in materials:
        mat_id = await db.create_material(name, unit, min_qty)
        material_ids.append(mat_id)
        # Добавляем начальный остаток
        await db.add_material_transaction(
            material_id=mat_id,
            transaction_type='income',
            quantity=quantity,
            price_per_unit=100.0,
            user_id=1,  # Предполагаем, что есть пользователь с id=1
            notes="Начальный остаток"
        )
        print(f"✓ Создан материал: {name} ({unit})")
    
    # Создаем товары
    products = [
        ("Диван угловой", "Угловой диван для гостиной"),
        ("Кресло", "Мягкое кресло"),
        ("Стол", "Обеденный стол"),
    ]
    
    product_ids = []
    for name, desc in products:
        prod_id = await db.create_product(name, desc)
        product_ids.append(prod_id)
        print(f"✓ Создан товар: {name}")
    
    # Создаем нормы расхода для дивана
    if len(product_ids) > 0 and len(material_ids) >= 3:
        await db.add_product_material_norm(product_ids[0], material_ids[0], 15.0)  # Ткань
        await db.add_product_material_norm(product_ids[0], material_ids[1], 8.0)   # Пена
        await db.add_product_material_norm(product_ids[0], material_ids[2], 12.0)  # Фурнитура
        print(f"✓ Добавлены нормы расхода для товара: {products[0][0]}")
    
    print("\n✅ Тестовые данные созданы!")
    print("\nДля использования:")
    print("1. Запустите бота: python bot/main.py")
    print("2. Откройте бота в Telegram и отправьте /start")
    print("3. Первый пользователь получит роль 'admin'")

if __name__ == "__main__":
    asyncio.run(init_test_data())

