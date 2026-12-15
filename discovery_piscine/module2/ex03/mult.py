#!/usr/bin/env python3
while True:
    x= int(input("Enter the first number:"))
    y= int (input("Enter the Second number:"))

    z= x*y
    print(f"{x} x {y} = {z}")
    
    if(z>0):
           print("The result is positive")
    else:
                print("The result is negative")
          
