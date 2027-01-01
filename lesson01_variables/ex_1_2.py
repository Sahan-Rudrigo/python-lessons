Bill_total = float(input("Enter the total bill amount: "))
N_people = int(input("Enter the number of people: "))
tip_percentage = float(input("Enter the tip percentage (e.g., 15 for 15%): "))

tip_amount = Bill_total * (tip_percentage / 100)
total_amount = Bill_total + tip_amount

amount_per_person = total_amount / N_people

print(f"Tip amount: ${tip_amount:.2f}")
print(f"Total amount (including tip): ${total_amount:.2f}")
print(f"Amount per person: ${amount_per_person:.2f}")

