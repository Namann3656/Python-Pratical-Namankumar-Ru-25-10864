# Name: Naman Kumar
# Roll Number: ERP-RU-25-10864
# Unit: 2
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

total_operations = 0

def log_op():
    global total_operations
    total_operations += 1

def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)

def fibonacci(n):
    return n if n <= 1 else fibonacci(n - 1) + fibonacci(n - 2)

def rec_sum(arr):
    return 0 if not arr else arr[0] + rec_sum(arr[1:])

def binary_search(arr, target, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] > target:
        return binary_search(arr, target, low, mid - 1)
    else:
        return binary_search(arr, target, mid + 1, high)

def apply_discount(price, discount=10, tax=18):
    discounted = price - (price * discount / 100)
    return round(discounted + (discounted * tax / 100), 2)

while True:
    print("\n--- Functional Pipeline & Recursive Toolkit ---")
    print("1. Factorial & Fibonacci")
    print("2. Recursive Sum & Binary Search")
    print("3. Default & Keyword Args Demo")
    print("4. Lambda / Filter / Map Pipeline")
    print("0. Exit")

    ch = int(input("Enter choice: "))
    if ch == 0:
        print(f"Total operations executed: {total_operations}")
        break

    elif ch == 1:
        n = int(input("Enter n: "))
        print(f"Factorial({n}) =", factorial(n))
        print("Fibonacci series:", [fibonacci(i) for i in range(n)])
        log_op()

    elif ch == 2:
        nums = sorted(list(map(int, input("Enter numbers separated by space: ").split())))
        target = int(input("Enter element to search: "))
        print("Sorted list:", nums)
        print("Recursive Sum:", rec_sum(nums))
        idx = binary_search(nums, target)
        print("Binary Search index:", idx)
        log_op()

    elif ch == 3:
        p = float(input("Enter base price: "))
        print("Default (10% off, 18% tax):", apply_discount(p))
        print("Keyword (tax=5, discount=20):", apply_discount(price=p, tax=5, discount=20))
        log_op()

    elif ch == 4:
        nums = list(map(int, input("Enter integers (include negatives): ").split()))
        non_neg = list(filter(lambda x: x >= 0, nums))
        evens = list(filter(lambda x: x % 2 == 0, non_neg))
        squared = list(map(lambda x: x ** 2, evens))
        discounted = list(map(lambda x: round(x * 0.9, 2), non_neg))
        print("Non-negative:", non_neg)
        print("Evens:", evens)
        print("Squared evens:", squared)
        print("10% Discounted:", discounted)
        log_op()
    else:
        print("Invalid choice.")
