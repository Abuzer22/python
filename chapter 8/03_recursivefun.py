# RECURSION FUNCTION.
# factorial(0) = 1
# factorial(1) = 1
# factorial(2) = 2 X 1
# factorial(3) = 3 X 2 X 1
# factorial(n) = n x factorial (n-1)

def recursion(n):
    if(n==0 or n==1):
        return 1
    return n * recursion(n-1)

n = int(input("Enter a number "))
print(f" The factorail of Number is : {recursion(n)}" )