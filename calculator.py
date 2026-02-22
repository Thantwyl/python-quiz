# Calculator

def add(num1, num2):
    return num1 + num2

def subtract(num1, num2):
    return num1 - num2

def multiply(num1, num2):
    return num1 * num2

def division(num1, num2):
    if num2 == 0:
        return {"error": "ZeroDivisionError: Cannot divide by zero."}
    else:
        return num1 / num2
    
print("Calculator")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

while True:
    choice = input("Enter your selection (1/2/3/4) : ")
    if choice in ("1", "2", "3", "4"):
        num1 = float(input("Enter the first Number : "))
        num2 = float(input("Enter the second number : "))
        if choice == "1":
            print(f"The result of {num1} + {num2} is : ", add(num1, num2))
        elif choice == "2":
            print(f"The result of {num1} - {num2} is : ", subtract(num1, num2))
        elif choice == "3":
            print(f"The result of {num1} * {num2} is : ", multiply(num1, num2))
        elif choice == "4":
            print(f"The result of {num1} / {num2} is : ", division(num1, num2)) 
        next_calculation = str(input("Do you want to perform another calculation? (yes/no) : "))
        if next_calculation.lower() != "yes":
            print("Thank you for using the calculator. Goodbye!")
            break     
    else:    
        print("Invalid input. Please select a valid option (1/2/3/4).")
    