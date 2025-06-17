print("Welcome to tip calculator.")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would like to give? 10, 12, or 15? "))
people = int(input("How many people to split the bill? "))
bill_with_tip = tip / 100 * bill + bill
bill_per_person = bill_with_tip / people
final_bill = round(bill_per_person, 2)
print(f"Each person shoild pay: ${final_bill}")