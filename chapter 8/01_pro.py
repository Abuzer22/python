# 1. Write a program using functions to find greatest of three numbers.
def greatest(a,b,c):
    if(a>b and a>c):
        return a
    if(b>a and b>c):
        return b
    if(c>b and a<c):
        return c

print(greatest(8,16,45))