"""
Name: Samarjeet Singh
Roll Number: RU-25-11268
Unit: 2 - Python Collections, Modules & Functions
Question Number: 2.2 - Functional Data Pipeline & Recursive Toolkit
"""

operation_count = 0


def record_operation(label="operation", *, successful=True):
    """Demonstrates a default argument and a keyword-only argument."""
    global operation_count
    operation_count += 1
    status = "success" if successful else "attempted"
    print(f"Operation log: {label} ({status}); total operations = {operation_count}")


def recursive_fibonacci(position):
    if position < 0:
        raise ValueError("Position cannot be negative.")
    if position <= 1:
        return position
    return recursive_fibonacci(position - 1) + recursive_fibonacci(position - 2)


def recursive_factorial(number):
    if number < 0:
        raise ValueError("Factorial is not defined for negative integers.")
    if number <= 1:
        return 1
    return number * recursive_factorial(number - 1)


def recursive_list_sum(values):
    if not values:
        return 0
    return values[0] + recursive_list_sum(values[1:])


def recursive_binary_search(sorted_values, target, low=0, high=None):
    if high is None:
        high = len(sorted_values) - 1
    if low > high:
        return -1
    middle = (low + high) // 2
    if sorted_values[middle] == target:
        return middle
    if target < sorted_values[middle]:
        return recursive_binary_search(sorted_values, target, low, middle - 1)
    return recursive_binary_search(sorted_values, target, middle + 1, high)


def describe_user(name, role="Student", *, active=True):
    """Shows default, positional and keyword argument usage."""
    return f"Name: {name} | Role: {role} | Active: {active}"


def transform_values(values, discount_percent=10):
    non_negative = list(filter(lambda number: number >= 0, values))
    even_values = list(filter(lambda number: number % 2 == 0, non_negative))
    discounted = list(map(lambda number: round(number * (1 - discount_percent / 100), 2), even_values))
    squared = list(map(lambda number: number ** 2, even_values))
    return non_negative, even_values, discounted, squared


def read_number_list():
    raw = input("Enter numbers separated by spaces: ").strip()
    try:
        return [float(part) for part in raw.split()]
    except ValueError as error:
        raise ValueError("Every list item must be numeric.") from error


def main():
    while True:
        print("\n========== FUNCTIONAL DATA PIPELINE ==========")
        print("1. Recursive Fibonacci")
        print("2. Recursive factorial")
        print("3. Recursive list sum")
        print("4. Recursive binary search")
        print("5. Lambda/filter/map data pipeline")
        print("6. Function arguments and scope demonstration")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                n = int(input("Enter Fibonacci position (0-30): "))
                if n > 30:
                    raise ValueError("Use a position from 0 to 30 to keep recursion practical.")
                print("Fibonacci value:", recursive_fibonacci(n))
                record_operation("Fibonacci", successful=True)
            elif choice == "2":
                n = int(input("Enter a number (0-900): "))
                if n > 900:
                    raise ValueError("Please enter a number no greater than 900.")
                print("Factorial:", recursive_factorial(n))
                record_operation("Factorial")
            elif choice == "3":
                values = read_number_list()
                print("Recursive sum:", recursive_list_sum(values))
                record_operation("List sum")
            elif choice == "4":
                values = sorted(read_number_list())
                target = float(input("Enter target value: "))
                position = recursive_binary_search(values, target)
                print("Sorted list:", values)
                print("Target index:", position if position >= 0 else "Not found")
                record_operation("Binary search")
            elif choice == "5":
                values = read_number_list()
                discount = float(input("Discount percentage (0-100): "))
                if not 0 <= discount <= 100:
                    raise ValueError("Discount must be between 0 and 100.")
                clean, evens, discounted, squared = transform_values(values, discount)
                print("Non-negative values:", clean)
                print("Even values:", evens)
                print("Discounted even values:", discounted)
                print("Squared even values:", squared)
                record_operation("Lambda/filter/map pipeline")
            elif choice == "6":
                name = input("Enter name: ").strip() or "Student"
                print(describe_user(name, role="Python Learner", active=True))
                print("Local function variables are created inside describe_user().")
                print("Global operation_count:", operation_count)
                record_operation(label="Scope demonstration", successful=True)
            elif choice == "0":
                print("Total operations executed:", operation_count)
                break
            else:
                print("Invalid choice. Please try again.")
                record_operation("Invalid menu selection", successful=False)
        except (ValueError, RecursionError) as error:
            print("Input/processing error:", error)
            record_operation("Failed operation", successful=False)


if __name__ == "__main__":
    main()
