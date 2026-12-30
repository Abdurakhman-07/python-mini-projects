current_savings = float(input())
monthly_deposit = float(input())
months = int(input())
for i in range(months):
    current_savings = monthly_deposit + current_savings
    print("Month", i + 1, ":", current_savings, "rub")
print("Total saved after", months, "months:", current_savings, "rub")
