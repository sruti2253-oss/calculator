

print("----- Calculator -----")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Modulus")

choice = int(input("Choose operation (1-5): "))

if choice == 1:
    print("Answer =", a + b)

elif choice == 2:
    print("Answer =", a - b)

elif choice == 3:
    print("Answer =", a * b)

elif choice == 4:
    if b != 0:
        print("Answer =", a / b)
    else:
        print("Cannot divide by zero")

elif choice == 5:
    print("Answer =", a % b)

else:
    print("Invalid choice")
