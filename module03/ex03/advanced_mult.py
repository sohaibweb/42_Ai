#!/usr/bin/env python

i = 0
while i <= 10:
    print(f"Table of {i}:", end=" ")
    j = 0
    while j <= 10:
        print(j * i, end=" ")
        j += 1
    print()
    i += 1
