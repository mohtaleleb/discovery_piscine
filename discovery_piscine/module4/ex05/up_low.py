#!/usr/bin/env python3

x = input()

y = ""

for i in x:
    if i.isupper():
        y += i.lower()
    else:
        y += i.upper()

print(y)
