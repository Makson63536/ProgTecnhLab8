"""Повышенное задание 4: CLI-калькулятор для запуска через Poetry."""
import argparse


def main():
    parser = argparse.ArgumentParser(description="Простой калькулятор")
    parser.add_argument("operation", choices=("add", "sub", "mul", "div"))
    parser.add_argument("a", type=float, help="первое число")
    parser.add_argument("b", type=float, help="второе число")
    args = parser.parse_args()

    if args.operation == "add":
        result = args.a + args.b
    elif args.operation == "sub":
        result = args.a - args.b
    elif args.operation == "mul":
        result = args.a * args.b
    else:
        if args.b == 0:
            parser.error("делить на ноль нельзя")
        result = args.a / args.b
    print(f"Результат: {result:g}")


if __name__ == "__main__":
    main()
