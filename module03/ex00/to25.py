#!/usr/bin/env python

number = int(input("Enter a number less than 25 : "))

if number >= 25:
    print("Error")
else:
    for nbr in range(number, 26):
        print(f"Inside the loop, my variable is {nbr}")

