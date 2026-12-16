#!/usr/bin/env python3

x = [2, 8, 9, 48, 8, 22, -12, 2]
print(x)

y = []

for i in range(len(x)):
    if x[i] > 5:
        y = y + [x[i] + 2]

print(y)
