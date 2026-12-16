#!/usr/bin/env python3

x = [2, 8, 9, 48, 8, 22, -12, 2]

print(x)

y = set()

for i in range(len(x)):
    if x[i] > 5:
        y.add(x[i] + 2)

print(y)
