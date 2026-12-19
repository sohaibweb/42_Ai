#!/usr/bin/env python
import sys


def count_it() -> None:
    args = sys.argv

    if len(args) == 1:
        return print("none")

    print(f"parameters: {len(args) - 1}")
    for arg in args[1:]:
        print(f"{arg}: {len(arg)}")


if __name__ == "__main__":
    count_it()
