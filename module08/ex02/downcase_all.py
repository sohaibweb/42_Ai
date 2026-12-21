#!/usr/bin/env python3
import sys


def downcase_all() -> str | list[str]:
    args = sys.argv
    arr = []
    if len(args) < 2:
        return "none"

    for arg in args[1:]:
        arr.append(arg.lower())

    return arr


if __name__ == "__main__":
    args = downcase_all()
    if args == "none":
        print(args)
    else:
        for arg in args:
            print(arg)
