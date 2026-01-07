try:
    rent = int(input("Enter flat rent: "))
    food_cost = int(input("Enter total food cost: "))
    
    electricity_units = int(input("Enter total electricity units used: "))
    charge_per_unit = int(input("Enter electricity charge per unit: "))
    
    persons = int(input("Enter number of persons in the flat: "))

    if persons <= 0:
        print("Number of persons must be greater than zero!")
    else:
        electricity_bill = electricity_units * charge_per_unit
        total_expense = rent + food_cost + electricity_bill
        per_person_cost = total_expense / persons

        print("\n----- Rent Calculation Result -----")
        print("Total Rent:", rent)
        print("Total Food Cost:", food_cost)
        print("Electricity Bill:", electricity_bill)
        print("Total Expense:", total_expense)
        print("Each person has to pay:", round(per_person_cost, 2))

except ValueError:
    print("Invalid input! Please enter numeric values only.")
