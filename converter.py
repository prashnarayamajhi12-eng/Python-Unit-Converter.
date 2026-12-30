
# =====================================
#          PYTHON UNIT CONVERTER
# =====================================

# 1. Conversion Functions

def km_to_miles(km):
    return km * 0.621371


def miles_to_km(miles):
    return miles * 1.60934


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


def kg_to_pounds(kg):
    return kg * 2.20462


def pounds_to_kg(pounds):
    return pounds * 0.453592


# 2. Display Menu

def show_menu():
    print("\n========== UNIT CONVERTER ==========")
    print("1. Kilometres to Miles")
    print("2. Miles to Kilometres")
    print("3. Celsius to Fahrenheit")
    print("4. Fahrenheit to Celsius")
    print("5. Kilograms to Pounds")
    print("6. Pounds to Kilograms")
    print("0. Exit")
    print("====================================")


# 3. Main Program

while True:

    show_menu()

    choice = input("Enter your choice (0-6): ").strip()

    # Exit option
    if choice == "0":
        print("\nThank you for using Unit Converter!")
        break

    # Handle conversion
    try:

        if choice == "1":
            number = float(input("Enter kilometres: "))
            result = km_to_miles(number)
            print(f"Result: {result:.2f} miles")

        elif choice == "2":
            number = float(input("Enter miles: "))
            result = miles_to_km(number)
            print(f"Result: {result:.2f} kilometres")

        elif choice == "3":
            number = float(input("Enter Celsius: "))
            result = celsius_to_fahrenheit(number)
            print(f"Result: {result:.2f} Fahrenheit")

        elif choice == "4":
            number = float(input("Enter Fahrenheit: "))
            result = fahrenheit_to_celsius(number)
            print(f"Result: {result:.2f} Celsius")

        elif choice == "5":
            number = float(input("Enter kilograms: "))
            result = kg_to_pounds(number)
            print(f"Result: {result:.2f} pounds")

        elif choice == "6":
            number = float(input("Enter pounds: "))
            result = pounds_to_kg(number)
            print(f"Result: {result:.2f} kilograms")

        else:
            print("Invalid menu option! Please choose between 0 and 6.")

    except ValueError:
        print("Invalid input! Please enter a valid number.")

    except Exception as error:
        print(f"Something went wrong: {error}")
