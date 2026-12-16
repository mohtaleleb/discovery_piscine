#!/usr/bin/env python3

x = [2, 8, 9, 48, 8, 22, -12, 2]
y = x.copy()

print("Original list:", x)

for i in range(y):
    y[i] += 2

print("New list:", y)
