def calculator():
    print("=== Simple Calculator ===")
    print("Available operations: +, -, *, /")
    
    try:
        # Get first number
        num1 = float(input("Enter the first number: "))
        
        # Get operation
        operation = input("Enter operation (+, -, *, /): ").strip()
        
        # Get second number
        num2 = float(input("Enter the second number: "))
        
        # Perform calculation based on operation
        if operation == '+':
            result = num1 + num2
            print(f"\n{num1} + {num2} = {result}")
        elif operation == '-':
            result = num1 - num2
            print(f"\n{num1} - {num2} = {result}")
        elif operation == '*':
            result = num1 * num2
            print(f"\n{num1} * {num2} = {result}")
        elif operation == '/':
            if num2 != 0:
                result = num1 / num2
                print(f"\n{num1} / {num2} = {result}")
            else:
                print("\nError: Cannot divide by zero!")
        else:
            print(f"\nError: '{operation}' is not a valid operation. Please use +, -, *, or /")
    
    except ValueError:
        print("\nError: Please enter valid numbers!")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")

# Run the calculator
if __name__ == "__main__":
    calculator()

# Example run with sample inputs:
print("\n" + "="*50)
print("EXAMPLE RUN:")
print("="*50)

# Simulating user inputs for demonstration
print("Enter the first number: 15.5")
num1 = 15.5

print("Enter operation (+, -, *, /): *")
operation = "*"

print("Enter the second number: 4.2")
num2 = 4.2

# Perform the calculation
if operation == '*':
    result = num1 * num2
    print(f"\n{num1} * {num2} = {result}")

print("\nAnother example:")
print("Enter the first number: 800")
num1 = 800

print("Enter operation (+, -, *, /): /")
operation = "/"

print("Enter the second number: 8")
num2 = 8

if operation == '/':
    result = num1 / num2
    print(f"\n{num1} / {num2} = {result}")