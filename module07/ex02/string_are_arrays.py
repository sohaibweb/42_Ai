#!/usr/bin/env python
import sys


def string_are_arrays() -> None:
    args = sys.argv
    x = 0

    if len(sys.argv) != 2:
        return print("none")

    for letter in args[1]:
        if letter == 'z':
            x += 1
            print(letter, end="")
    if x == 0:
        print("none")


if __name__ == "__main__":
    string_are_arrays()
