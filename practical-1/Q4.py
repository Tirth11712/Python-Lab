choice = input("Enter the operation you want to perform (+, -, *, /): ")

n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))

if choice == '+':
    print(n1 + n2)
elif choice == '-': 
    print(n1 - n2)
elif choice == '*':
    print(n1 * n2)
elif choice == '/':
    if n2 != 0:
        print(n1 / n2)
    else:
        print("Error: Division by zero is not allowed.")
    
