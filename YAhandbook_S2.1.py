name = input() 
price = int(input())
weight = int(input())
vneseno = int(input())
itogo = weight * price
sdacha = vneseno - itogo
print("=" * 16 + "Чек" + "=" * 16)
print(f"Товар:{name:>29}")
print(f"Цена:{f'{weight}кг * {price}руб/кг':>30}")
print(f"Итого:{itogo:>26}руб")
print(f"Внесено:{vneseno:>24}руб")
print(f"Сдача:{sdacha:>26}руб")
print("=" * 35)