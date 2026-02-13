import math

def calculator():
    while True:
        print("\n===== Advanced Calculator =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power (x^y)")
        print("6. Square Root")
        print("7. Sin")
        print("8. Cos")
        print("9. Tan")
        print("10. Log (base 10)")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == '0':
            print("Calculator closed.")
            break

        elif choice in ['1', '2', '3', '4', '5']:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == '1':
                print("Result:", num1 + num2)

            elif choice == '2':
                print("Result:", num1 - num2)

            elif choice == '3':
                print("Result:", num1 * num2)

            elif choice == '4':
                if num2 != 0:
                    print("Result:", num1 / num2)
                else:
                    print("Error! Division by zero.")

            elif choice == '5':
                print("Result:", num1 ** num2)

        elif choice == '6':
            num = float(input("Enter number: "))
            if num >= 0:
                print("Result:", math.sqrt(num))
            else:
                print("Invalid input! Cannot take square root of negative number.")

        elif choice == '7':
            angle = float(input("Enter angle in degrees: "))
            print("Result:", math.sin(math.radians(angle)))

        elif choice == '8':
            angle = float(input("Enter angle in degrees: "))
            print("Result:", math.cos(math.radians(angle)))

        elif choice == '9':
            angle = float(input("Enter angle in degrees: "))
            print("Result:", math.tan(math.radians(angle)))

        elif choice == '10':
            num = float(input("Enter number: "))
            if num > 0:
                print("Result:", math.log10(num))
            else:
                print("Invalid input! Log only for positive numbers.")

        else:
            print("Invalid choice! Try again.")

calculator()