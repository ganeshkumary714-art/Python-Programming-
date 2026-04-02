num1 = float(input("Enter first number: "))
op = input("Enter operator(+, -, *, /): ")
num2 = float(input("Enter Second number: "))

if op == '+':
    print("Result: ", num1 + num2)
elif op == '-':
    print("Result: ", num1 - num2)
elif op == '*':
    print("Result: ", num1 * num2)
elif op == '/':
    if num2 != 0:
        print("Result: ", num1 / num2)
    else:
        print("ERROR: Cannot divide by zero.")
else:
    print("Invalid operator.")