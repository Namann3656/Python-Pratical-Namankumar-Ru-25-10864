# Name: Naman Kumar
# Roll Number: ERP-RU-25-10864
# Unit: 2
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate():
    print("\nOperations: +, -, *, /, pow, sqrt, log, sin, cos, tan, history, exit")
    while True:
        op = input("\nEnter operation: ").strip().lower()
        if op == "exit":
            break
        if op == "history":
            for i, entry in enumerate(history, 1):
                print(f"{i}. {entry}")
            continue

        result = None
        expr = ""
        try:
            if op in ("+", "-", "*", "/", "pow"):
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
                if op == "+":
                    result = a + b
                elif op == "-":
                    result = a - b
                elif op == "*":
                    result = a * b
                elif op == "/":
                    if b == 0:
                        raise ZeroDivisionError("Cannot divide by zero.")
                    result = a / b
                elif op == "pow":
                    result = math.pow(a, b)
                expr = f"{a} {op} {b} = {result}"

            elif op in ("sqrt", "log", "sin", "cos", "tan"):
                x = float(input("Enter number (degrees for trig): "))
                if op == "sqrt":
                    if x < 0:
                        raise NegativeSqrtError("Cannot take square root of a negative number.")
                    result = math.sqrt(x)
                elif op == "log":
                    if x <= 0:
                        raise ValueError("Logarithm undefined for non-positive numbers.")
                    result = math.log(x)
                elif op == "sin":
                    result = math.sin(math.radians(x))
                elif op == "cos":
                    result = math.cos(math.radians(x))
                elif op == "tan":
                    result = math.tan(math.radians(x))
                expr = f"{op}({x}) = {round(result, 6)}"
            else:
                print("Unsupported operation.")
                continue

        except NegativeSqrtError as e:
            print("Custom Error:", e)
        except ZeroDivisionError as e:
            print("Math Error:", e)
        except OverflowError:
            print("Error: Result too large (Overflow).")
        except ValueError as e:
            print("Input Error:", e)
        else:
            history.append(expr)
            print("Result:", expr)
        finally:
            print(f"[AUDIT] Total valid calculations logged: {len(history)}")

calculate()
