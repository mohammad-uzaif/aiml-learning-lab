def calculator(a, b, operation):
    if operation == '+':
        return a + b
    elif operation == '-':
        return a - b
    elif operation == '*':
        return a * b
    elif operation == '/':
        # Handle division by zero
        if b == 0:
            return "Error: Division by zero is not allowed"
        return a / b
    else:
        return "Invalid operation"

# Example Usage:

a = int(input("Enter First Number:"))
b = int(input("Enter Second Number:"))
op =input("Enter operator:")

result = calculator(a,b,op)
print("Result :",result)
