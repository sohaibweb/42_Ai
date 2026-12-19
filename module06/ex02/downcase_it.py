#!/usr/bin/env python
import sys


def downcase_it() -> None:
    args = sys.argv

    if len(args) == 2:
        print(args[1].lower())
    else:
        print("none")


if __name__ == "__main__":
    downcase_it()
