# QN
# Create a program that acts as a simple calculator. It should take two numbers and an operator (+, -, *, /) as input and perform the corresponding arithmetic operation. Add comments to explain each part of the code.

num1 = float(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /): ")
num2 = float(input("Enter second number: "))

result = eval(str(num1) + operator + str(num2))

print("Result:", result)


