# Function to add two numbers
def add(a, b):
    return a + b

# Function to subtract the second number from the first
def subtract(a, b):
    return a - b

# Function to multiply two numbers
def multiply(a, b):
    return a * b

# Function to divide the first number by the second
# Prevents division by zero by returning an error message
def divide(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a / b

# Ask for a valid number and keep prompting until the user enters one
# This prevents crashes from invalid input such as letters or blank entries

def get_valid_number(prompt):
    while True:
        user_input = input(prompt)
        try:
            return float(user_input)
        except ValueError:
            print("Invalid input. Please enter a number only.")

# Main program loop allows multiple calculations in one session
def main():
    print("Basic Calculator")
    print("Type 'exit' at any time to quit.")

    # Keep asking until the user decides to stop
    while True:
        # Ask for the operation to perform
        operation = input("Choose operation (add, subtract, multiply, divide): ").strip().lower()

        # Allow the user to exit the program
        if operation == "exit":
            print("Goodbye!")
            break

        # Get the two numbers for the calculation
        a = get_valid_number("Enter first number: ")
        b = get_valid_number("Enter second number: ")

        # Perform the selected operation
        if operation == "add":
            result = add(a, b)
        elif operation == "subtract":
            result = subtract(a, b)
        elif operation == "multiply":
            result = multiply(a, b)
        elif operation == "divide":
            result = divide(a, b)
        else:
            print("Invalid operation. Please choose add, subtract, multiply, or divide.")
            continue

        # Display the result to the user
        print("Result:", result)
        print("-" * 20)


# Run the program when the script is executed
if __name__ == "__main__":
    main()

