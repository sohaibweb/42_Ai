#!/usr/bin/env python
import sys


def upcase_it() -> None:
    args = sys.argv

    if len(args) == 2:
        print(args[1].upper())
    else:
        print("none")


if __name__ == "__main__":
    upcase_it()
