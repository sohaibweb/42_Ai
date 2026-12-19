#!/usr/bin/env python


def play_with_lists() -> None:
    original_list = [2, 8, 9, 48, 8, 22, -12, 2]
    new_list = []

    for arg in original_list:
        if arg > 5:
            new_list.append(arg + 2)
    print(original_list)
    print(new_list)


if __name__ == "__main__":
    play_with_lists()
