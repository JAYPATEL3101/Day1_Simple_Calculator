#Simple Calculator
#take input from the user
num1 = float (input("Enter your first number: "))
operator = input("Enter an operator(/,*,+,-): ")
num2 = float(input("Enter your second number: "))

#perform operation based on the operator
if operator == '/':
    if num2!= 0 :
        result = "num1/num2"
    else:
        result = "Error! Division by zero."
    result = num1 / num2
elif operator == '*':
    result = num1 * num2
elif operator == '+':
    result = num1 + num2
elif operator == '-':
    result = num1 - num2
else:
    result = "Invalid operator"

print("Result: ", result)
    