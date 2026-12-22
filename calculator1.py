# Project 01: Interactive Calculator & Unit Converter


def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Please enter a valid number!")


# Calculator functions
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero!"
    return a / b


# Unit converter functions
def km_to_miles(km):
    return km * 0.621371

def celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32

def kg_to_pounds(kg):
    return kg * 2.20462


# Main program
def main():
    while True:
        print("\n===== MY CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Unit Converter")
        print("6. Currency Converter")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice in ["1", "2", "3", "4"]:
            a = get_number("Enter first number: ")
            b = get_number("Enter second number: ")

            if choice == "1":
                print("Result:", add(a, b))
            elif choice == "2":
                print("Result:", subtract(a, b))
            elif choice == "3":
                print("Result:", multiply(a, b))
            else:
                print("Result:", divide(a, b))

        elif choice == "5":
            print("\n1. KM to Miles")
            print("2. Celsius to Fahrenheit")
            print("3. KG to Pounds")

            unit = input("Choose conversion: ")
            value = get_number("Enter value: ")

            if unit == "1":
                print("Miles:", round(km_to_miles(value), 2))
            elif unit == "2":
                print("Fahrenheit:", round(celsius_to_fahrenheit(value), 2))
            elif unit == "3":
                print("Pounds:", round(kg_to_pounds(value), 2))
            else:
                print("Invalid conversion choice!")

        elif choice == "6":
            amount = get_number("Enter amount: ")
            rate = get_number("Enter exchange rate: ")
            print("Converted amount:", round(amount * rate, 2))

        elif choice == "7":
            print("Thank you for using my calculator!")
            break

        else:
            print("Invalid choice! Please select 1 to 7.")


# Start the program
if __name__ == "__main__":
    main()
    
