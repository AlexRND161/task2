price = float(input("Напишите цену товара: "))
discount = int(input("Напишите размер скидки: "))
discount_price = price * (1 - discount / 100)
print(discount_price)