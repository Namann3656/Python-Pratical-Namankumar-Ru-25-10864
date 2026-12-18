# Name: Naman Kumar
# Roll Number: ERP-RU-25-10864
# Unit: 1
# Question: 1.1 - Menu-Driven Number Theory & Pattern Suite

import math

while True:
    print("\n--- Number Theory & Pattern Suite ---")
    print("1. Prime Factors & Prime Check")
    print("2. Armstrong & Palindrome Check")
    print("3. GCD & LCM Calculation")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Feature (Placeholder)")
    print("0. Exit")

    try:
        choice = int(input("Enter choice: "))
    except ValueError:
        print("Invalid input! Enter a number.")
        continue

    if choice == 0:
        print("Exiting program.")
        break

    elif choice == 5:
        pass  # Placeholder for future option
        print("Feature coming soon.")

    elif choice == 1:
        n = int(input("Enter a positive integer: "))
        if n <= 1:
            print(f"{n} is not prime.")
            continue
        is_prime = all(n % i != 0 for i in range(2, int(n ** 0.5) + 1))
        print(f"{n} is {'Prime' if is_prime else 'Not Prime'}")
        temp, factors, d = n, [], 2
        while temp > 1:
            while temp % d == 0:
                factors.append(d)
                temp //= d
            d += 1
        print("Prime factors:", factors)

    elif choice == 2:
        n = int(input("Enter a non-negative integer: "))
        s = str(n)
        armstrong = sum(int(d) ** len(s) for d in s) == n
        palindrome = s == s[::-1]
        print(f"Armstrong: {armstrong} | Palindrome: {palindrome}")

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        gcd_val = math.gcd(a, b)
        lcm_val = abs(a * b) // gcd_val if gcd_val else 0
        print(f"GCD: {gcd_val} | LCM: {lcm_val}")

    elif choice == 4:
        rows = int(input("Enter number of rows: "))
        for i in range(1, rows + 1):
            print(" " * (rows - i), end="")
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    else:
        print("Invalid choice! Try again.")
        continue
