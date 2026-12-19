#!/usr/bin/env python
import sys


def aff_rev_params() -> None:    # reversed()
    args = sys.argv
    n = len(args) - 1

    if len(args) > 3:
        while n != 0:
            print(args[n])
            n -= 1
    else:
        print("none")


if __name__ == "__main__":
    aff_rev_params()
