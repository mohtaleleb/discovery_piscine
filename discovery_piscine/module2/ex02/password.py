#!/usr/bin/env python3
password = "Python is awesome"

while True:
    x = input("Enter your Password:")

    if(x == password):
        print("ACCESS GRANTED")
        break
    else:
        print("ACCESS DENIED")

