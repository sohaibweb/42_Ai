#!/usr/bin/env python
import sys


def free_range() -> None:
    args = sys.argv
    if len(sys.argv) != 3:
        return print("none")

    start = int(args[1])
    end = int(args[2])
    arr = []
    if start > end:
        return print("The start cannot be bigger than the end.")

    for num in range(start, end + 1):
        arr.append(num)
    print(arr)


if __name__ == "__main__":
    free_range()
