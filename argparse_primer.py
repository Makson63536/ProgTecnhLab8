"""Среднее задание 8: простая программа с аргументами командной строки."""
import argparse


def main():
    parser = argparse.ArgumentParser(description="Приветствие пользователя")
    parser.add_argument("name", help="имя пользователя")
    parser.add_argument(
        "--times", type=int, default=1, help="сколько раз вывести приветствие"
    )
    args = parser.parse_args()
    if args.times < 1:
        parser.error("--times должно быть не меньше 1")
    for _ in range(args.times):
        print(f"Привет, {args.name}!")


if __name__ == "__main__":
    main()
