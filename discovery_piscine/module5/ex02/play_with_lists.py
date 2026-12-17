#!/usr/bin/env python3

numbers = [2, 8, 9, 48, 8, 22, -12, 2]

new_numbers = []

for i in numbers:
    if i > 5:
        new_numbers.append(i + 2)

print(numbers)
print(new_numbers)
