#!/usr/bin/env python
import sys


def shrink(arg: str) -> None:
    print(arg[:8])


def enlarge(arg: str) -> None:
    n = 8 - len(arg)
    str = "Z" * n
    print(arg + str)


if __name__ == "__main__":
    args = sys.argv
    if len(args) == 1:
        print("none")
        sys.exit()

    for arg in args[1:]:
        if len(arg) == 8:
            print(arg)
        elif len(arg) > 8:
            shrink(arg)
        else:
            enlarge(arg)
