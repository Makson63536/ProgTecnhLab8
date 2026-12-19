import argparse


def calculate(operation, first, second):
    if operation == "add":
        return first + second
    if operation == "sub":
        return first - second
    if operation == "mul":
        return first * second
    if operation == "div":
        if second == 0:
            raise ValueError("на ноль делить нельзя")
        return first / second
    raise ValueError(f"неизвестная операция: {operation}")


def main():
    parser = argparse.ArgumentParser(description="CLI-калькулятор")
    parser.add_argument("operation", choices=("add", "sub", "mul", "div"))
    parser.add_argument("first", type=float)
    parser.add_argument("second", type=float)
    args = parser.parse_args()
    try:
        result = calculate(args.operation, args.first, args.second)
    except ValueError as error:
        parser.error(str(error))
    print(f"Результат: {result:g}")


if __name__ == "__main__":
    main()
