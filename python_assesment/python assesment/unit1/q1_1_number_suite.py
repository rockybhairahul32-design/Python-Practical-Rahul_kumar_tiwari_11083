# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 1 | Question: 1.1
# Menu-Driven Number Theory & Pattern Suite

def read_int(prompt, minimum=None):
    """Read an integer with explicit type casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)            # explicit type casting str -> int
        except ValueError:
            print("  Invalid input: please enter a whole number.")
            continue
        if minimum is not None and value < minimum:
            print(f"  Number must be >= {minimum}.")
            continue
        return value


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def prime_factors(n):
    factors, d = [], 2
    while n > 1:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
        if d * d > n and n > 1:
            factors.append(n)
            break
    return factors


def option_prime():
    n = read_int("Enter a number (>= 2): ", 2)
    print(f"{n} is {'a prime' if is_prime(n) else 'not a prime'} number.")
    print("Prime factors:", " x ".join(map(str, prime_factors(n))))


def option_armstrong_palindrome():
    n = read_int("Enter a non-negative number: ", 0)
    digits = str(n)
    power = len(digits)
    arm_sum = sum(int(d) ** power for d in digits)
    print(f"{n} is {'an Armstrong' if arm_sum == n else 'not an Armstrong'} number.")
    print(f"{n} is {'a Palindrome' if digits == digits[::-1] else 'not a Palindrome'}.")


def option_gcd_lcm():
    a = read_int("First number (>0): ", 1)
    b = read_int("Second number (>0): ", 1)
    x, y = a, b
    while y:
        x, y = y, x % y          # % operator (Euclid)
    gcd = x
    lcm = (a * b) // gcd
    print(f"GCD({a}, {b}) = {gcd}")
    print(f"LCM({a}, {b}) = {lcm}")


def option_pyramid():
    rows = read_int("Number of rows (1-15): ", 1)
    for i in range(1, rows + 1):
        print(" " * (rows - i) + " ".join(str(j) for j in range(1, i + 1)))


def main():
    while True:
        print("\n===== NUMBER THEORY & PATTERN SUITE =====")
        print("1. Prime check & prime factors")
        print("2. Armstrong & Palindrome")
        print("3. GCD & LCM")
        print("4. Numeric pyramid")
        print("5. (Future option - coming soon)")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice not in ("0", "1", "2", "3", "4", "5"):
            print("Invalid choice, try again.")
            continue                      # re-prompt
        if choice == "0":
            print("Goodbye!")
            break                         # exit
        elif choice == "1":
            option_prime()
        elif choice == "2":
            option_armstrong_palindrome()
        elif choice == "3":
            option_gcd_lcm()
        elif choice == "4":
            option_pyramid()
        else:
            pass                          # placeholder for future option
            print("This option is not implemented yet.")


if __name__ == "__main__":
    main()
