shift_hours = float(input())
hourly_rate = float(input())
shifts_count = int(input())
shift_pay = shift_hours * hourly_rate
full_month = shift_pay * shifts_count
if shifts_count >= 15:
    print(
        "bonus:2000",
        "\n",
        "One shift:",
        shift_pay,
        "\n",
        "For full month:",
        full_month + 2000,
    )
else:
    print(
        "No bonus", "\n," "One shift:", shift_pay, "\n", "for full month:", full_month
    )
