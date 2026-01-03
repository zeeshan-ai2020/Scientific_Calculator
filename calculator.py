#!/usr/bin/env python3
"""
Scientific Calculator
A scientific calculator that performs basic operations and advanced mathematical functions.
"""

import math

def add(x, y):
    """Add two numbers."""
    return x + y

def subtract(x, y):
    """Subtract two numbers."""
    return x - y

def multiply(x, y):
    """Multiply two numbers."""
    return x * y

def divide(x, y):
    """Divide two numbers."""
    if y == 0:
        return "Error: Division by zero is not allowed!"
    return x / y

def power(x, y):
    """Raise x to the power of y."""
    return x ** y

def square_root(x):
    """Calculate square root of x."""
    if x < 0:
        return "Error: Cannot calculate square root of negative number!"
    return math.sqrt(x)

def logarithm(x, base=10):
    """Calculate logarithm of x with given base (default base 10)."""
    if x <= 0:
        return "Error: Cannot calculate logarithm of non-positive number!"
    if base <= 0 or base == 1:
        return "Error: Invalid base for logarithm!"
    return math.log(x, base)

def natural_log(x):
    """Calculate natural logarithm (base e) of x."""
    if x <= 0:
        return "Error: Cannot calculate natural logarithm of non-positive number!"
    return math.log(x)

def sine(x):
    """Calculate sine of x (in degrees)."""
    return math.sin(math.radians(x))

def cosine(x):
    """Calculate cosine of x (in degrees)."""
    return math.cos(math.radians(x))

def tangent(x):
    """Calculate tangent of x (in degrees)."""
    return math.tan(math.radians(x))

def factorial(x):
    """Calculate factorial of x."""
    if x < 0:
        return "Error: Factorial is not defined for negative numbers!"
    if not float(x).is_integer():
        return "Error: Factorial is only defined for integers!"
    return math.factorial(int(x))

def absolute_value(x):
    """Calculate absolute value of x."""
    return abs(x)

def reciprocal(x):
    """Calculate reciprocal of x (1/x)."""
    if x == 0:
        return "Error: Cannot calculate reciprocal of zero!"
    return 1 / x

def display_menu():
    """Display the calculator menu."""
    print("\n" + "="*40)
    print("SCIENTIFIC CALCULATOR")
    print("="*40)
    print("Basic Operations:")
    print("1.  Add")
    print("2.  Subtract")
    print("3.  Multiply")
    print("4.  Divide")
    print("5.  Power (x^y)")
    print("6.  Square Root")
    print("7.  Logarithm (base 10)")
    print("8.  Natural Logarithm (ln)")
    print("Trigonometric Functions:")
    print("9.  Sine (sin)")
    print("10. Cosine (cos)")
    print("11. Tangent (tan)")
    print("Other Functions:")
    print("12. Factorial")
    print("13. Absolute Value")
    print("14. Reciprocal (1/x)")
    print("15. Exit")
    print("="*40)

def get_number(prompt):
    """Get a valid number from user input."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")

def main():
    """Main calculator function."""
    print("Welcome to the Scientific Calculator!")

    while True:
        display_menu()
        choice = input("Enter choice (1-15): ")

        if choice == '15':
            print("Thank you for using the Scientific Calculator. Goodbye!")
            break

        # Operations that require two numbers
        if choice in ['1', '2', '3', '4', '5']:
            num1 = get_number("Enter first number: ")
            num2 = get_number("Enter second number: ")

            if choice == '1':
                result = add(num1, num2)
                operation = "+"
            elif choice == '2':
                result = subtract(num1, num2)
                operation = "-"
            elif choice == '3':
                result = multiply(num1, num2)
                operation = "*"
            elif choice == '4':
                result = divide(num1, num2)
                operation = "/"
            elif choice == '5':
                result = power(num1, num2)
                operation = "^"

            if isinstance(result, str):  # Error message
                print(f"\nResult: {result}")
            else:
                print(f"\n{num1} {operation} {num2} = {result}")

        # Operations that require one number
        elif choice in ['6', '7', '8', '9', '10', '11', '12', '13', '14']:
            num = get_number("Enter number: ")

            if choice == '6':
                result = square_root(num)
                if isinstance(result, str):
                    print(f"\nResult: {result}")
                else:
                    print(f"\n√{num} = {result}")

            elif choice == '7':
                result = logarithm(num)
                if isinstance(result, str):
                    print(f"\nResult: {result}")
                else:
                    print(f"\nlog₁₀({num}) = {result}")

            elif choice == '8':
                result = natural_log(num)
                if isinstance(result, str):
                    print(f"\nResult: {result}")
                else:
                    print(f"\nln({num}) = {result}")

            elif choice == '9':
                result = sine(num)
                print(f"\nsin({num}°) = {result}")

            elif choice == '10':
                result = cosine(num)
                print(f"\ncos({num}°) = {result}")

            elif choice == '11':
                result = tangent(num)
                print(f"\ntan({num}°) = {result}")

            elif choice == '12':
                result = factorial(num)
                if isinstance(result, str):
                    print(f"\nResult: {result}")
                else:
                    print(f"\n{int(num)}! = {result}")

            elif choice == '13':
                result = absolute_value(num)
                print(f"\n|{num}| = {result}")

            elif choice == '14':
                result = reciprocal(num)
                if isinstance(result, str):
                    print(f"\nResult: {result}")
                else:
                    print(f"\n1/{num} = {result}")

        else:
            print("Invalid input! Please select a valid option (1-15).")

if __name__ == "__main__":
    main()