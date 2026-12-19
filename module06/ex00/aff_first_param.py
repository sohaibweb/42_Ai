#!/usr/bin/env python
import sys


def aff_first_param() -> None:
    args = sys.argv

    if len(args) < 3:
        print("none")
    else:
        print(args[1])


if __name__ == "__main__":
    aff_first_param()
