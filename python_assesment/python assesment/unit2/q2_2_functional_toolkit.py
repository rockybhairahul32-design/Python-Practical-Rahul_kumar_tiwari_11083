# Functional Data Pipeline & Recursive Toolkit

operations_count = 0          # global variable tracking total operations


def track():
    global operations_count   # global scope demonstration
    operations_count += 1


# ---------- (a) Recursion ----------
def fibonacci(n):
    track()
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    track()
    return 1 if n <= 1 else n * factorial(n - 1)


def list_sum(lst):
    track()
    return 0 if not lst else lst[0] + list_sum(lst[1:])


def binary_search(lst, target, low=0, high=None):
    track()
    if high is None:
        high = len(lst) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)


# ---------- (b) Arguments & scope ----------
def greet(name, greeting="Hello", punctuation="!"):
    track()
    local_msg = f"{greeting}, {name}{punctuation}"     # local scope
    return local_msg


def scope_demo():
    x = "local x"
    print("Inside function:", x, "| operations so far:", operations_count)


# ---------- (c) Pipeline ----------
def pipeline(data):
    cleaned = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * 0.9, 2), cleaned))
    squared = list(map(lambda x: x ** 2, cleaned))
    return cleaned, evens, discounted, squared


while True:
    print("\n1. Recursion toolkit  2. Arguments & scope  3. Data pipeline  0. Exit")
    ch = input("Choice: ").strip()
    if ch == "1":
        n = int(input("Enter n (small, e.g. 10): "))
        print("Fibonacci series:", [fibonacci(i) for i in range(n)])
        print(f"{n}! =", factorial(n))
        nums = sorted(int(x) for x in input("Enter numbers (space separated): ").split())
        print("Recursive sum:", list_sum(nums))
        t = int(input("Search for: "))
        idx = binary_search(nums, t)
        print(f"Found at index {idx}" if idx != -1 else "Not found")
    elif ch == "2":
        print(greet("Asha"))
        print(greet("Asha", "Namaste"))
        print(greet(punctuation="?", name="Ravi", greeting="Hi"))   # keyword arguments
        scope_demo()
    elif ch == "3":
        data = [float(x) for x in input("Enter numbers (space separated, include negatives): ").split()]
        c, e, d, s = pipeline(data)
        print("Without negatives :", c)
        print("Even numbers      :", e)
        print("10% discounted    :", d)
        print("Squared           :", s)
        track()
    elif ch == "0":
        print("Total operations executed:", operations_count)
        break
    else:
        print("Invalid choice.")
