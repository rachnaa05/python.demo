while True:
    print("\n========== MENU ==========")
    print("1. Check even or odd")
    print("2. Largest of three numbers")
    print("3. Multiplication table")
    print("4. Prime numbers in a range")
    print("5. Exit")
    choice = int(input("Enter your choice (1-5): "))

    if choice == 1:
        n = int(input("Enter a number: "))
        if n % 2 == 0:
            print(n, "is Even")
        else:
            print(n, "is Odd")

    elif choice == 2:
        a = float(input("Enter the first number: "))
        b = float(input("Enter the second number: "))
        c = float(input("Enter the third number: "))

        if a >= b and a >= c:
            largest = a
        elif b >= a and b >= c:
            largest = b
        else:
            largest = c
        print("Largest number is", largest)

    elif choice == 3:
        n = int(input("Enter a number: "))
        for i in range(1, 11):
            print(n, "x", i, "=", n * i)

    elif choice == 4:
        low = int(input("Enter the lower limit: "))
        high = int(input("Enter the upper limit: "))

        print("Prime numbers between", low, "and", high, ":")
        for num in range(low, high + 1):
            if num < 2:
                continue
            is_prime = True
            for i in range(2, num):
                if num % i == 0:
                    is_prime = False
                    break
            if is_prime:
                print(num, end=" ")
        print()

    elif choice == 5:
        print("Exiting the program. Thank you!")
        break

    else:
        print("Invalid choice. Please enter 1 to 5.")
