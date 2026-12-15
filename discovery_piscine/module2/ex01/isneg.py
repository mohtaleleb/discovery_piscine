#!/usr/bin/env python3
while True:
    x = int(input("Enter your number:"))

    if(x > 0):
        print("This number is positive.")
    elif(x < 0):
        print("This number is negative.")
    elif(x == 0):
        print("This number is both positive and negative.")
