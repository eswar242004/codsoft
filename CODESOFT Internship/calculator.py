def calculator():
    print("=== CODSOFT Simple Calculator ===")
    print("Supported operations: +  -  *  /  %  **")
    try:
        num1 = float(input("Enter first number: "))
        operation = input("Enter operation (+, -, *, /, %, **): ").strip()
        num2 = float(input("Enter second number: "))

        operations = {
            '+': num1 + num2,
            '-': num1 - num2,
            '*': num1 * num2,
            '/': "Error! Division by zero." if num2 == 0 else num1 / num2,
            '%': num1 % num2,
            '**': num1 ** num2
        }

        result = operations.get(operation, "Invalid operation selected.")
        print("Result:", result)
    except ValueError:
        print("Invalid input. Please enter numeric values only.")

if __name__ == "__main__":
    calculator()
