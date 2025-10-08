# 1. Write a program to print multiplication table of a given number using for loop.

n = int(input( " Enter your No. :"))

for i in range (1,11):
    print(f"{n} x {i} = {n*i}")