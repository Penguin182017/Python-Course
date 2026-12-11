print("=" * 5, "SIMPLE CALCULATOR", "=" * 5)

f_number = float(input("Enter first number: "))
s_number = float(input("Enter second number: "))

operation = input("Choose operation (+, -, *, /): ")

if operation == "+":
    print("Result: ", f_number + s_number)

elif operation == "-":
    print("Result:", f_number - s_number)

elif operation == "*":
    print("Result: ", f_number * s_number)

elif operation == "/":
    # making sure it does not have errors!!!
    if s_number == 0:
        print("Cannot divide by zero!")
    else:
        print("Result: ", f_number / s_number)

else:
    print("Sorry but thats not a operation!")
