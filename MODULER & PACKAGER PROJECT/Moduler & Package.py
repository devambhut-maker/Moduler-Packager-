
import datetime
import time
import math
import random
import uuid
import string


def main():

    while True:
        print("\n===== MULTI UTILITY TOOLKIT =====")
        print("1. Date and Time")
        print("2. Mathematical Operations")
        print("3. Random Data Generation")
        print("4. UUID Generation")
        print("5. File Operations")
        print("6. Module Exploration")
        print("7. Exit")

        ch = input("Enter your choice: ")

        # Date and Time
        if ch == "1":
            print("Current Date:", datetime.datetime.now())
            print("Custom Date:", datetime.datetime.now().strftime("%d-%m-%Y"))

            start = time.time()
            input("Press Enter to Stop Stopwatch")
            print("Time:", round(time.time()-start, 2))

        # Mathematical Operations
        elif ch == "2":
            print("1. Factorial")
            print("2. Compound Interest")
            print("3. Trigonometry")
            print("4. Area of Circle")

            op = input("Enter choice: ")

            if op == "1":
                n = int(input("Enter number: "))
                print("Factorial:", math.factorial(n))

            elif op == "2":
                p = float(input("Principal: "))
                r = float(input("Rate: "))
                t = float(input("Time: "))
                print("Interest:", p*(1+r/100)**t-p)

            elif op == "3":
                a = float(input("Enter angle: "))
                print("Sin:", math.sin(math.radians(a)))
                print("Cos:", math.cos(math.radians(a)))

            elif op == "4":
                r = float(input("Enter radius: "))
                print("Area:", math.pi*r*r)

        # Random Operations
        elif ch == "3":
            print("1. Random Number")
            print("2. Random List")
            print("3. Password")
            print("4. OTP")

            op = input("Enter choice: ")

            if op == "1":
                print(random.randint(1, 100))

            elif op == "2":
                print(random.sample(range(1, 101), 5))

            elif op == "3":
                chars = string.ascii_letters + string.digits
                print(''.join(random.choice(chars) for i in range(8)))

            elif op == "4":
                print("OTP:", random.randint(100000, 999999))

        # UUID
        elif ch == "4":
            print("Unique ID:", uuid.uuid4())

        # File Operations
        elif ch == "5":
            print("1. Create File")
            print("2. Write File")
            print("3. Read File")
            print("4. Append File")

            op = input("Enter choice: ")
            name = input("Enter file name: ")

            if op == "1":
                open(name, "w").close()
                print("File Created!")

            elif op == "2":
                data = input("Enter data: ")
                with open(name, "w") as f:
                    f.write(data)
                print("Data Written!")

            elif op == "3":
                try:
                    with open(name, "r") as f:
                        print(f.read())
                except FileNotFoundError:
                    print("File Not Found!")

            elif op == "4":
                data = input("Enter data: ")
                with open(name, "a") as f:
                    f.write("\n" + data)
                print("Data Appended!")

        # Module Exploration
        elif ch == "6":
            print("Math Module Attributes:")
            print(dir(math))

        # Exit
        elif ch == "7":
            print("Thank You for Using Toolkit!")
            break

        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main()




# ===== MULTI UTILITY TOOLKIT =====

# 1. Date and Time
# 2. Mathematical Operations
# 3. Random Data Generation
# 4. UUID Generation
# 5. File Operations
# 6. Module Exploration
# 7. Exit




# Enter your choice: 1

# 2. Date and Time
# Current Date: 2026-12-08 10:30:45
# Custom Date: 08-12-2026

# Press Enter to Stop Stopwatch

# Time: 5.25






# 3. Mathematical Operations

# 1. Factorial
# 2. Compound Interest
# 3. Trigonometry
# 4. Area of Circle

# Enter choice: 1

# Enter number: 5

# Factorial: 120

# Compound Interest
# Enter choice: 2

# Principal: 1000
# Rate: 5
# Time: 2

# Interest: 102.5

# Trigonometry
# Enter choice: 3

# Enter angle: 30

# Sin: 0.49999999999999994
# Cos: 0.8660254037844387

# Area of Circle
# Enter choice: 4

# Enter radius: 5

# Area: 78.53981633974483





# 4. Random Data Generation

# 1. Random Number
# 2. Random List
# 3. Password
# 4. OTP

# Enter choice: 1

# 57

# Random List
# Enter choice: 2

# [12, 45, 67, 89, 23]

# Password
# Enter choice: 3

# aB72kP9x

# OTP
# Enter choice: 4

# OTP: 583921





# 5. UUID Generation

# Enter your choice: 4

# Unique ID:
# 550e8400-e29b-41d4-a716-446655440000




# 6. File Operations

# Create File
# Enter choice: 1
# Enter file name: example.txt

# File Created!

# Write File
# Enter choice: 2
# Enter file name: example.txt
# Enter data: Hello Python

# Data Written!

# Read File
# Enter choice: 3
# Enter file name: example.txt

# Hello Python

# Append File
# Enter choice: 4
# Enter file name: example.txt
# Enter data: Welcome to Python

# Data Appended!






# 7. Module Exploration

# Enter your choice: 6

# Math Module Attributes:

# ['__doc__', '__file__', '__name__',
# 'acos', 'asin', 'atan', 'ceil',
# 'comb', 'cos', 'factorial', 'floor',
# 'log', 'pi', 'sin', 'sqrt', 'tan']




# 8. Exit

# Enter your choice: 7

# Thank You for Using Toolkit!