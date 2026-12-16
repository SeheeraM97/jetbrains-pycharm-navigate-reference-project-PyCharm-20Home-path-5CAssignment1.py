num1 = float(input("Enter first number:"))
num2 = float(input("Enter second number:"))

print("choose operator: +,-,*,/,%,**,//")
op = input("Enter operator:")

if op == "+":
    print("Answer:", num1+num2)

elif op == "-":
    print("Answer:", num1-num2)

elif op == "+":
    print("Answer:", num1*num2)

elif op == "/":
    if num2 == 0:
        print("Error: Cannot divide by zero")
    else:
        print("Answer:", num1/num2)

elif op == "%":
    if num2 == 0:
       print("Error: Cannot divide by zero")
    else:
        print("Answer:", num1%num2)

elif op == "**":
    print("Answer:", num1**num2)

elif op == "//":
    if num2 == 0:
        print("Error: Cannot divide by zero")
    else:
        print("Answer:", num1//num2)