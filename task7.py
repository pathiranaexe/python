# Input monthly budget
try:
    budget = float(input("Enter your monthly budget: "))
except ValueError:
    print("Invalid input. Please enter a numeric value for the budget.")
    exit()

# Input expenses until "done" is entered
expenses = []
i = 1
while True:
    try:
        expense_input = input(f"Enter expense {i} (or 'done' to finish): ")
        if expense_input.lower() == "done":
            if not expenses:
                print("Please enter at least one expense.")
                continue
            break
        expense = float(expense_input)
        expenses.append(expense)
        i += 1
    except ValueError:
        print("Invalid input. Please enter a valid number for the expense.")

# Calculate total expenses and remaining balance
total_expenses = sum(expenses)
remaining_balance = budget - total_expenses

# Display results
RED = '\033[91m'
RESET = '\033[0m'

print(RED + "\n" + "="*30)
print(f"Monthly Budget:    {budget:.2f}")
print(f"Total Expenses:    {total_expenses:.2f}")
print("-" * 30)
print(f"Remaining Balance: {remaining_balance:.2f}")
print("="*30 + RESET)

if remaining_balance < 0:
    print(RED + "Warning: You have exceeded your budget!" + RESET)
elif remaining_balance == 0:
    print(RED + "Notice: You have used your entire budget." + RESET)
elif remaining_balance < 500:
    print(RED + "Warning: Your remaining balance is less than 500 LKR!" + RESET)
else:
    print(RED + "Good job! You are within your budget." + RESET)
