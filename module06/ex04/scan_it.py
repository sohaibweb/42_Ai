#!/usr/bin/env python
import sys


def scan_it() -> None:
    args = sys.argv

    if len(args) == 3:
        result = args[2].count(args[1])
        if result == 0:
            print("Not Found ")
        else:
            print(result)
    else:
        print("none")


if __name__ == "__main__":
    scan_it()
