print("Welcome to the tip calculator!")
total_bill = int(input("What was the total bill? $"))
tip = int(input("How much tip would you like to give? 10, 12, or 15? "))
split_the_amount = int(input("How many people to split the bill?"))

# total_amount = float((total_bill * (tip/100)) /split_the_amount)
total_amount = float((total_bill + ((total_bill * tip)/100)) / split_the_amount)

total_amount = format(total_amount, ".2f")

print("Each person should pay: $",total_amount)