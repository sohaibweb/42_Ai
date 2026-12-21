#!/usr/bin/env python


def array_of_names(persons: dict[str, str]) -> list[str]:
    arr = []
    for key, value in persons.items():
        key_value = key.capitalize() + " " + value
        arr.append(key_value)
    return arr


if __name__ == "__main__":
    persons = {
        "jean": "valjean",
        "grace": "hopper",
        "xavier": "niel",
        "fifi": "brindacier"
        }
    print(array_of_names(persons))
