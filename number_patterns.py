
def number_triangle(rows):
    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


def reverse_triangle(rows):
    for i in range(rows, 0, -1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


def number_pyramid(rows):
    for i in range(1, rows + 1):
        print("  " * (rows - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


def inverted_pyramid(rows):
    for i in range(rows, 0, -1):
        print("  " * (rows - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


while True:
    print("\n================================")
    print("      NUMBER PATTERN GENERATOR")
    print("================================")
    print("1. Number Triangle")
    print("2. Reverse Number Triangle")
    print("3. Number Pyramid")
    print("4. Inverted Number Pyramid")
    print("5. Exit")

    try:
        choice = int(input("\nEnter your choice: "))

        if choice == 5:
            print("Thank you for using Number Pattern Generator!")
            break

        if choice < 1 or choice > 4:
            print("Invalid choice!")
            continue

        rows = int(input("Enter number of rows: "))

        if rows <= 0:
            print("Enter a positive number.")
            continue

        if rows > 50:
            print("Maximum allowed rows is 50.")
            continue

        print("\nGenerated Pattern:")

        if choice == 1:
            number_triangle(rows)
        elif choice == 2:
            reverse_triangle(rows)
        elif choice == 3:
            number_pyramid(rows)
        elif choice == 4:
            inverted_pyramid(rows)

    except ValueError:
        print("Please enter valid numbers.")
