#!/usr/bin/env python


def find_the_redheads(dupont_family: dict[str, str]) -> list[str]:
    arr = []
    for key, value in dupont_family.items():
        if value == "red":
            arr.append(key)
    return arr


if __name__ == "__main__":
    dupont_family = {
        "florian": "red",
        "marie": "blond",
        "virginie": "brunette",
        "david": "red",
        "franck": "red"
    }
    print(find_the_redheads(dupont_family))
