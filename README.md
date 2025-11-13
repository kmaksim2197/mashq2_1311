# Onlayn Do'kon Inventar Tizimi

Oddiy onlayn do'kon uchun inventar boshqarish tizimi.

## Klasslar

### `Product`
- **Maxfiy atributlar:** `__name`, `__price`, `__stock`
- `purchase(quantity)` — mijoz sotib oladi, zaxira kamayadi
- Agar zaxira yetmasa — `False` qaytaradi
- `is_available()` — mahsulot mavjudligini tekshiradi

### `InventoryManager`
- Barcha mahsulotlarni boshqaradi
- Faqat u zaxirani o‘zgartira oladi (`restock`)
- `add_product()` — yangi mahsulot qo‘shish
- `get_product(name)` — mahsulotni olish

## Foydalanish

```python
# Mahsulot yaratish
laptop = Product("Laptop", 12000000, 5)

# Inventar yaratish va mahsulot qo'shish
inventory = InventoryManager()
inventory.add_product(laptop)

# Mijoz sotib olishi
if laptop.purchase(2):
    print("Sotib olindi! Qoldiq:", laptop.get_stock())  # 3
else:
    print("Mahsulot sotuvda yo'q")

# Zaxira tugasa
laptop.purchase(3)  # False
print("Mavjudmi?", laptop.is_available())  # False

# Admin zaxira qo'shishi
inventory.restock("Laptop", 10)
print("Yangi zaxira:", laptop.get_stock())  # 10
