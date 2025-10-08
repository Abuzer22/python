# 6. Write a program to calculate the factorial of a given number using for loop.

n = int(input(" Enter Your Number : "))

fact = 1

for i in range (1, n+1 ):
    print(f"{fact} x {i} = {fact*i}")
    fact = fact *  i
   

print(fact)