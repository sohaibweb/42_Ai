#!/usr/bin/env python

import sys

def parameters() -> None:
    print(len(sys.argv) - 1)


if __name__ == "__main__":
    parameters()