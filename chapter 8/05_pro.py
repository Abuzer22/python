'''5.
Write a python function to print first n lines of the following pattern:
***
** - for n = 3
*'''
# 😊😊😊😊😊😊
''' print("***")     #- for n = 3
    print("**")     #- for n = 3
    print("*")     #- for n = 3  '''

def pattern(n):
    if n==0:
        return "Hello"
    print("*"*n)
    pattern(n-1)

n = int(input("Enter No. : "))
pattern(n)