def calculate(number1,symbol,number2):
    if symbol=='+':
        return number1 + number2
    elif symbol=='-':
        return number1 - number2
    elif symbol=='*':
        return number1 * number2
    elif symbol=='/':
        if number2==0:
            return "Cannot divide by zero"
        return number1 / number2
    else:
        return "Invalid symbol"
while True:
    print("1.Calculate")
    print("2. Clear")
    print("3. Exit")
    choice = input("Enter your choice:")
    if choice == "1":
        try:
            number1 = float(input("Enter first number:"))
            symbol=input("Enter operator(+,-,*,/):")
            number2=float(input("Enter second number:"))
            result = calculate(number1,symbol,number2)
            print("Result:",result)
        except ValueError:
            print("Invalid input! Enter numbers only.")
    elif choice=="2":
        print("Calculation cleared!")
    elif choice=="3":
        print("Thank you for using the calculator!")
        break
    else:
        print("Invalid choice")