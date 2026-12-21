#!/usr/bin/env python

def add_one(parameter: int) -> None:
    x = parameter + 1
    return x


if __name__ == "__main__":
    parameter = 41
    print(f"Before calling add_one: {parameter}")
    parameter = add_one(parameter)
    print(f"After calling add_one: {parameter}")

