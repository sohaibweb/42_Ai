#!/usr/bin/env python

def greetings_for_all(name: str = "noble stranger.") -> None:
    x = isinstance(name, str)
    if x:
        print(f"Hello, {name}")
    else:
        print("Error! It was not a name.$")


if __name__ == "__main__":
    greetings_for_all("Alexandra")
    greetings_for_all("Wil")
    greetings_for_all()
    greetings_for_all(42)
