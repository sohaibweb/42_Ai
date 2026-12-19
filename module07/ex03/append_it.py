#!/usr/bin/env python
import sys


def append_it() -> None:
    args = sys.argv

    if len(args) < 2:
        return print("none")

    for arg in args[1:]:
        if arg == "ism":
            pass
        elif "ism" not in arg:
            print(arg + "ism")
        else:
            print(arg)


if __name__ == "__main__":
    append_it()
