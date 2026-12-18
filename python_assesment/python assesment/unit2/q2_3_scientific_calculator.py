# Fault-Tolerant Scientific Calculator & Logger
import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


history = []


def calc(op, a, b=None):
    if op == "add": return a + b
    if op == "sub": return a - b
    if op == "mul": return a * b
    if op == "div": return a / b                  # may raise ZeroDivisionError
    if op == "pow": return math.pow(a, b)         # may raise OverflowError
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot take square root of a negative number.")
        return math.sqrt(a)
    if op == "log": return math.log(a) if b is None else math.log(a, b)   # ValueError
    if op == "sin": return math.sin(math.radians(a))
    if op == "cos": return math.cos(math.radians(a))
    if op == "tan": return math.tan(math.radians(a))
    raise ValueError("Unknown operation.")


TWO_ARG = {"add", "sub", "mul", "div", "pow"}
ONE_ARG = {"sqrt", "log", "sin", "cos", "tan"}

print("Operations:", ", ".join(sorted(TWO_ARG | ONE_ARG)), "| 'history' | 'quit'")
while True:
    op = input("\nOperation: ").strip().lower()
    if op == "quit":
        break
    if op == "history":
        for i, h in enumerate(history, 1):
            print(f"{i}. {h['op']}({h['args']}) = {h['result']}")
        continue
    result = None
    try:
        if op in TWO_ARG:
            a, b = float(input("First number: ")), float(input("Second number: "))
            args = (a, b)
        elif op in ONE_ARG:
            a = float(input("Number (degrees for trig): "))
            args = (a,)
        else:
            raise ValueError("Unknown operation.")
        result = calc(op, *args)
    except ValueError as e:
        print("Value error:", e)
    except ZeroDivisionError:
        print("Error: division by zero.")
    except OverflowError:
        print("Error: result too large.")
    except NegativeSqrtError as e:
        print("Custom error:", e)
    else:
        print("Result:", result)
        history.append({"op": op, "args": args, "result": result})
    finally:
        print(f"[Audit] operation='{op}' | valid calculations so far: {len(history)}")
print("Session ended.")
