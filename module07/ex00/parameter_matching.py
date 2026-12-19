#!/usr/bin/env python
import sys


def parameter_matching() -> None:
    args = sys.argv
    if len(args) != 2:
        return print("none")

    if args[1] == input("What was the parameter? "):
        print("Good job!")
    else:
        print("Nope, sorry...")


if __name__ == "__main__":
    parameter_matching()
