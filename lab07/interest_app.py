print("Welcome to the interest app!")

def investment_value(start, interest_rate, tax_rate, deposit, years):
    balance = start
    for _ in range(1, years + 1):
        interest_earned = balance * interest_rate
        taxes = interest_earned * tax_rate
        balance += (interest_earned - taxes + deposit)
    return balance

def years_to_reach_goal(start, interest_rate, tax_rate, deposit, goal):
    years = 0
    balance = start
    while balance < goal:
        interest_earned = balance * interest_rate
        taxes = interest_earned * tax_rate
        balance += (interest_earned - taxes + deposit)
        years += 1
    return years

while True:
    response = input("Respond with 'final balance', 'years to reach goal' or 'quit': ").strip().lower()

    if response == "final balance":
        Initial_Investment = float(input("Enter initial investment without commas and dollar sign: "))
        while Initial_Investment <= 0:
            Initial_Investment = float(input("Enter amount greater than 0: "))
        Interest_Rate = float(input("Enter interest rate as a decimal: "))
        while Interest_Rate <= 0:
            Interest_Rate = float(input("Interest rate must be greater than 0: "))
        Tax_Rate = float(input("Enter tax rate as a decimal: "))
        while Tax_Rate <= 0:
            Tax_Rate = float(input("Tax rate must be greater than 0: "))
        Annual_Deposit = float(input("Enter annual deposit amount: "))
        while Annual_Deposit <= 0:
            Annual_Deposit = float(input("Annual deposit must be greater than 0: "))
        Years = int(input("Enter number of years for investment: "))
        while Years <= 0:
            Years = int(input("Years must be greater than 0: "))

        Final_Balance = investment_value(Initial_Investment, Interest_Rate, Tax_Rate, Annual_Deposit, Years)
        print(f"The investment will be worth ${Final_Balance:,.2f}")



    elif response == "years to reach goal":
        Initial_Investment = float(input("Enter initial investment without commas and dollar sign: "))
        while Initial_Investment <= 0:
            Initial_Investment = float(input("Enter amount greater than 0: "))
        Interest_Rate = float(input("Enter interest rate as a decimal: "))
        while Interest_Rate <= 0:
            Interest_Rate = float(input("Interest rate must be greater than 0: "))
        Tax_Rate = float(input("Enter tax rate as a decimal: " ))
        while Tax_Rate <= 0:
            Tax_Rate = float(input("Tax rate must be greater than 0: "))
        Annual_Deposit = float(input("Enter annual deposit amount: "))
        while Annual_Deposit <= 0:
            Annual_Deposit = float(input("Annual deposit must be greater than 0: "))
        Goal = float(input("Enter final investment goal: "))
        while Goal <= 0:
            Goal = int(input("Goal must be greater than 0: "))

        Number_of_Years = years_to_reach_goal(Initial_Investment, Interest_Rate, Tax_Rate, Annual_Deposit, Goal)
        print(f"It will take {Number_of_Years} years to reach goal")

    elif response == "quit":
        break














