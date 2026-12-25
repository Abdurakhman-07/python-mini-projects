from math import ceil

laptop_price = float(input())
saved_money = float(input())
monthly_income = float(input())
money_left = laptop_price - saved_money
percent_laptop = (saved_money / laptop_price) * 100
monthly_left = ceil(money_left / monthly_income)
print("Money left to save:", int(money_left))
print("Percent a laptop price:", round(100 - percent_laptop, 1), "%")
print("Left full month:", monthly_left)
