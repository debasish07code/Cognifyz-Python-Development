def add(x,y):
    return x+y 

def subtract(x,y):
    return x-y 

def multiply(x,y):
    return x*y 

def division(x,y):
    if y!=0:
        return x/y
    else:
        return "Error : Divison by zero is not possible"

def modulo(x,y):
    return x%y 

print("\t\t\t Basic Calculator")
print("\t\t\t-------------------")

while True:
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    operator = input("Enter an operator(+, -, x, /, %): ").strip()

    if operator == "+":
        res = add(num1, num2)
    elif operator == "-":
        res = subtract(num1, num2)
    elif operator == "x":
        res = multiply(num1, num2)
    elif operator == "/":
        res = division(num1, num2)
    elif operator == "%":
        res = modulo(num1, num2)
    else:
        print("Error : Invalid Operator")
        continue
    
    print(f"The result of {num1} {operator} {num2} is : {res}")

    continue_choice = input("Want to perform another calculation ? (yes to continue, no to exit) : ").strip().lower()
    if continue_choice != "yes":
        print("Exiting....... Goodbye!!")
        break