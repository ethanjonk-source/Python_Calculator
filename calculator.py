import os

# Function to add two numbers
def add(num1, num2):
    return num1 + num2


# Function to subtract two numbers
def subtract(num1, num2):
    return num1 - num2


# Function to multiply two numbers
def multiply(num1, num2):
    return num1 * num2


# Function to divide two numbers
def divide(num1, num2):
    if num2 == 0:
        return "Error: Cannot divide by zero!"
    return num1 / num2


# Function to clear the CMD screen
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


# Sentinel variable controls when the loop stops
running = True

# Main calculator loop
while running:

    print("\n===== PYTHON CALCULATOR =====")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Clear screen")
    print("6. Exit")

    # Ask the user to select an operation
    choice = input("\nChoose an option: ")

    # Check if the user wants to exit
    if choice == "6":
        running = False
        print("Calculator closed. Goodbye!")

    # Clear the CMD screen
    elif choice == "5":
        clear_screen()

    # Perform a mathematical calculation
    elif choice in ["1", "2", "3", "4"]:

        # Get two numbers from the user
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            # Select the correct calculation function
            if choice == "1":
                result = add(num1, num2)

            elif choice == "2":
                result = subtract(num1, num2)

            elif choice == "3":
                result = multiply(num1, num2)

            elif choice == "4":
                result = divide(num1, num2)

            # Display the calculation result
            print("Result:", result)

        except ValueError:
            print("Invalid input! Please enter numbers only.")

    # Handle an invalid menu selection
    else:
        print("Invalid option! Please try again.")
