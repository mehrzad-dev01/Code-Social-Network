def calculate(operation: str, a: float, b: float) -> str:
    match operation:
        case "1":
            return f"{a} + {b} = {a + b}"
        case "2":
            return f"{a} - {b} = {a - b}"
        case "3":
            return f"{a} * {b} = {a * b}"
        case "4":
            if b == 0:
                return "Cannot divide by zero!"
            return f"{a} / {b} = {a / b}"
        case _:
            return "Invalid operation!"


OPERATIONS = (
    "Addition",
    "Subtraction",
    "Multiplication",
    "Division",
)


def read_number(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def main() -> None:
    for number, name in enumerate(OPERATIONS, start=1):
        print(f"{number}. {name}")

    choice = input("Choose operation: ")
    a = read_number("Enter first number: ")
    b = read_number("Enter second number: ")
    print(calculate(choice, a, b))


if __name__ == "__main__":
    main()
