def processing(type, num1, num2):
    match type:
        case "1":
            print(f"{num1} + {num2} = {num1 + num2}")
        case "2":
            print(f"{num1} - {num2} = {num1 - num2}")
        case "3":
            print(f"{num1} * {num2} = {num1 * num2}")
        case "4":
            if num2 == 0:
                print("Cannot divide by zero!")
            else:
                print(f"{num1} / {num2} = {num1 / num2}")
        case _:
            print("Invalid operation!")

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

sin = input("Choose operation: ")
num1 = float(input("Enter num1: "))
num2 = float(input("Enter num2: "))

processing(sin, num1, num2)