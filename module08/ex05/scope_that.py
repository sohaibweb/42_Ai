#!/usr/bin/env python

def add_one(parameter: int) -> None:
    parameter += 1


if __name__ == "__main__":
    parameter = 41
    print(f"Before calling add_one: {parameter}")
    add_one(parameter)
    print(f"After calling add_one: {parameter}")
