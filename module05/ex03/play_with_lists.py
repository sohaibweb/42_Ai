#!/usr/bin/env python

def play_with_lists() -> None:
    original_list = [2, 8, 9, 48, 8, 22, -12, 2]
    c = set()
    for n in original_list[0:]:
        if n > 5:
            c.add(n + 2)
    print(original_list)
    print(c)


if __name__ == "__main__":
    play_with_lists()
