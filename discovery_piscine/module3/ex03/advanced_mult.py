
#!/usr/bin/env python3

i = 0

while i <= 10:
    y = 0
    e= ""

    while y <= 10:
        e += str(i * y) + " "
        y += 1

    print("Table of", i, ":", e)
    i += 1
