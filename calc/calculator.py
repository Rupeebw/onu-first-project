# Basic Calculator with Four Functions and Custom Display

print("Welcome to the Basic Calculator!")

# Get numbers from the user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Show options
print("Choose an operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

# Get user choice
choice = input("Enter your choice (1/2/3/4): ")

# Perform the chosen operation
if choice == '1':
    result = num1 + num2
    operation = "addition"
elif choice == '2':
    result = num1 - num2
    operation = "subtraction"
elif choice == '3':
    result = num1 * num2
    operation = "multiplication"
elif choice == '4':
    if num2 != 0:
        result = num1 / num2
        operation = "division"
    else:
        print("Error: Cannot divide by zero!")
        exit()
else:
    print("Invalid choice! Please select 1, 2, 3, or 4.")
    exit()

# Display the result in your requested format
print(f"Here is operation {operation} - {result}")
