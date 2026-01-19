def add(a,b):
    return (a+b)
def subtract(a,b):
    return (a-b)
def multiply(a,b):
    return (a*b)
def divide(a,b):
    if b!=0:
        return (a/b)
    else:
        return "ERROR division by zero"
while True:
    print("\n--- Calculator Menu ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice=int(input("Enter your choice  "))
    if choice==5:
        print("Exiting caluculator")
        break
    if choice<1 and choice>5:
        print("Invalid choice ")
        continue
    a=float(input("Enter first Number   :  "))
    b=float(input("Enter second Number  :  "))
    if choice == 1:
        print("Result:", add(a, b))
    elif choice == 2:
        print("Result:", subtract(a, b))
    elif choice == 3:
        print("Result:", multiply(a, b))
    elif choice == 4:
        print("Result:", divide(a, b))

