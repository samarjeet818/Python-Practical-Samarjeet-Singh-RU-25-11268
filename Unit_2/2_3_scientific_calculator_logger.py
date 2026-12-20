"""
Name: Samarjeet Singh
Roll Number: RU-25-11268
Unit: 2 - Python Collections, Modules & Functions
Question Number: 2.3 - Fault-Tolerant Scientific Calculator & Logger
"""

import math


class NegativeSqrtError(Exception):
    """Raised when a real square root is requested for a negative value."""


def calculate(operation, first, second=None):
    if operation == "add":
        return first + second
    if operation == "subtract":
        return first - second
    if operation == "multiply":
        return first * second
    if operation == "divide":
        if second == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return first / second
    if operation == "power":
        return math.pow(first, second)
    if operation == "sqrt":
        if first < 0:
            raise NegativeSqrtError("Square root of a negative number is not real.")
        return math.sqrt(first)
    if operation == "log":
        if first <= 0:
            raise ValueError("Logarithm input must be greater than zero.")
        return math.log(first)
    if operation == "sin":
        return math.sin(math.radians(first))
    if operation == "cos":
        return math.cos(math.radians(first))
    if operation == "tan":
        angle = math.radians(first)
        if math.isclose(math.cos(angle), 0.0, abs_tol=1e-12):
            raise ValueError("Tangent is undefined for this angle.")
        return math.tan(angle)
    raise ValueError("Unknown operation.")


def main():
    history = []
    options = {
        "1": ("add", 2), "2": ("subtract", 2), "3": ("multiply", 2),
        "4": ("divide", 2), "5": ("power", 2), "6": ("sqrt", 1),
        "7": ("log", 1), "8": ("sin", 1), "9": ("cos", 1), "10": ("tan", 1),
    }

    while True:
        print("\n========== SCIENTIFIC CALCULATOR ==========")
        for key, (name, _) in options.items():
            print(f"{key}. {name.title()}")
        print("H. Show calculation history")
        print("0. Exit")
        choice = input("Choose an operation: ").strip().lower()
        if choice == "0":
            print("Calculator closed.")
            break
        if choice == "h":
            print("Valid calculation history:")
            for item in history:
                print(item)
            continue

        audit_status = "NOT COMPLETED"
        try:
            if choice not in options:
                raise ValueError("Invalid menu choice.")
            operation, operand_count = options[choice]
            first = float(input("Enter first value (or angle in degrees): "))
            second = float(input("Enter second value: ")) if operand_count == 2 else None
            if not math.isfinite(first) or (second is not None and not math.isfinite(second)):
                raise ValueError("Please enter finite numeric values.")
            result = calculate(operation, first, second)
        except NegativeSqrtError as error:
            print("Calculation error:", error)
        except ZeroDivisionError as error:
            print("Calculation error:", error)
        except OverflowError as error:
            print("Calculation overflow:", error)
        except ValueError as error:
            print("Input/calculation error:", error)
        else:
            expression = f"{operation}({first})" if second is None else f"{first} {operation} {second}"
            entry = f"{expression} = {result:.10g}"
            history.append(entry)
            print("Result:", result)
            audit_status = "SUCCESS"
        finally:
            print(f"Audit status: {audit_status}")
            print("Valid calculations stored:", len(history))


if __name__ == "__main__":
    main()
