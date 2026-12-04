# P6: Recursion 
# No loops inside the four functions.

# Base case: n is 0 or 1, return 1
# Recursive call: n * factorial(n - 1)
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Base case: n is 0 return 0, n is 1 return 1
# Recursive call: fibonacci(n - 1) + fibonacci(n - 2)
def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# Shows the first n terms (also recursive, no loop)
# Base case: i is equal to n, stop
# Recursive call: show_terms(i + 1, n)
def show_terms(i, n):
    if i == n:
        return
    print(fibonacci(i), end=" ")
    show_terms(i + 1, n)


# Base case: n is 0, return 0
# Recursive call: n + sum_numbers(n - 1)
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base case: list is empty (return False) or first item is the target (return True)
# Recursive call: search(items[1:], target)
def search(items, target):
    if len(items) == 0:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


# Main program
while True:
    print("\n--- Recursion Toolkit ---")
    print("1. Factorial")
    print("2. Fibonacci")
    print("3. Sum of 1 to n")
    print("4. Search in a list")
    print("5. Exit")
    choice = input("Choose: ")

    if choice == "1":
        n = int(input("Enter n: "))
        print("Factorial:", factorial(n))

    elif choice == "2":
        n = int(input("How many terms? "))
        print("The", n, "th Fibonacci number:", fibonacci(n))
        print("First", n, "terms: ", end="")
        show_terms(0, n)
        print()

    elif choice == "3":
        n = int(input("Enter n: "))
        print("Sum:", sum_numbers(n))

    elif choice == "4":
        text = input("Enter numbers separated by spaces: ")
        items = text.split()          # list of strings
        target = input("Enter number to search: ")
        print("Found:", search(items, target))

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")