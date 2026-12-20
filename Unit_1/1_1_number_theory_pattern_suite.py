""" 
Name: Samarjeet Singh
Roll Number: RU-25-11268
Unit: 1 - Python Fundamentals, Strings & Tuples
Question Number: 1.1 - Menu-Driven Number Theory & Pattern Suite
"""


def read_integer(prompt):
    """Read and validate an integer without terminating the program."""
    while True:
        raw_value = input(prompt).strip()
        try:
            return int(raw_value)
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def is_prime(number):
    if number < 2:
        return False
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False
    return True


def prime_factors(number):
    factors = []
    candidate = 2
    remaining = number
    while candidate * candidate <= remaining:
        while remaining % candidate == 0:
            factors.append(candidate)
            remaining //= candidate
        candidate += 1
    if remaining > 1:
        factors.append(remaining)
    return factors


def is_armstrong(number):
    digits = str(abs(number))
    power = len(digits)
    return number >= 0 and sum(int(digit) ** power for digit in digits) == number


def is_palindrome_number(number):
    text = str(number)
    return text == text[::-1]


def gcd_and_lcm(first, second):
    a, b = abs(first), abs(second)
    while b:
        a, b = b, a % b
    gcd_value = a
    lcm_value = 0 if first == 0 or second == 0 else abs(first * second) // gcd_value
    return gcd_value, lcm_value


def print_numeric_pyramid(rows):
    for row in range(1, rows + 1):
        for _ in range(rows - row):
            print(" ", end="")
        for number in range(1, row + 1):
            print(number, end=" ")
        print()


def run_demo():
    print("DEMO: Prime check and factors for 84")
    print("Prime:", is_prime(84))
    print("Prime factors:", prime_factors(84))
    print("\nDEMO: Armstrong and palindrome checks")
    print("153 is Armstrong:", is_armstrong(153))
    print("1221 is palindrome:", is_palindrome_number(1221))
    print("\nDEMO: GCD and LCM of 24 and 36")
    print("GCD, LCM:", gcd_and_lcm(24, 36))
    print("\nDEMO: Numeric pyramid")
    print_numeric_pyramid(4)


def main():
    while True:
        print("\n========== NUMBER THEORY & PATTERN SUITE ==========")
        print("1. Prime check and prime factors")
        print("2. Armstrong and palindrome verification")
        print("3. GCD and LCM")
        print("4. Numeric pyramid")
        print("5. Future option (placeholder)")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            number = read_integer("Enter a positive integer: ")
            if number <= 0:
                print("Please enter a positive integer.")
                continue
            print(f"{number} is prime: {is_prime(number)}")
            print("Prime factors:", prime_factors(number))
        elif choice == "2":
            number = read_integer("Enter a non-negative integer: ")
            if number < 0:
                print("Please enter a non-negative integer.")
                continue
            print(f"{number} is Armstrong: {is_armstrong(number)}")
            print(f"{number} is a palindrome: {is_palindrome_number(number)}")
        elif choice == "3":
            first = read_integer("Enter the first integer: ")
            second = read_integer("Enter the second integer: ")
            gcd_value, lcm_value = gcd_and_lcm(first, second)
            print(f"GCD = {gcd_value}; LCM = {lcm_value}")
        elif choice == "4":
            rows = read_integer("Enter number of pyramid rows (1-20): ")
            if not 1 <= rows <= 20:
                print("Rows must be between 1 and 20.")
                continue
            print_numeric_pyramid(rows)
        elif choice == "5":
            pass
            print("This option is reserved for a future feature.")
        elif choice == "0":
            print("Exiting the program.")
            break
        else:
            print("Invalid menu choice. Please try again.")
            continue


if __name__ == "__main__":
    import sys
    if "--demo" in sys.argv:
        run_demo()
    else:
        main()
