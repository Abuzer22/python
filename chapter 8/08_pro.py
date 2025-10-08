# 8.
# Write a python function to print multiplication table of a given number.

def table(i):
    for j in range(1,11):
        print(f"{i} x {j} = {i*j}")

i =int(input("Enter Number to print Table : "))
table(i)