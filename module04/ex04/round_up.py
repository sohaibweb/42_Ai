#!/usr/bin/env python

def ft_round_up() -> None:
    number = float(input("Give me a number: "))
    n = round(number)
    if number > n:
        number += 1
    print(round(number))


if __name__ == "__main__":
    ft_round_up()
