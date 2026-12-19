#!/usr/bin/env python


def main() -> None:
    first_number = int(input("Give me the first number: "))
    second_number = int(input("Give me the second number: "))
    print("Thank you!")
    print(f"{first_number} + {second_number} = ", first_number + second_number)
    print(f"{first_number} - {second_number} = ", first_number - second_number)
    print(f"{first_number} / {second_number} = ",
          round(first_number / second_number))
    print(f"{first_number} * {second_number} = ", first_number * second_number)


if __name__ == "__main__":
    main()
