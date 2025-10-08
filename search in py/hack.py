# if __name__ == '__main__':
#     x = int(input("Enter no.1 :"))
#     y = int(input("Enter no.2 :"))
#     z = int(input("Enter no.3 :"))
#     n = int(input("Enter no.4 :"))

# # List comprehension
# coordinates = [ [i, j, k] 
#                 for i in range(x + 1) 
#                 for j in range(y + 1) 
#                 for k in range(z + 1) 
#                 if (i + j + k) != n ]

# print(coordinates)
# print(type(coordinates))

# PRINT SQUARE AND CUBE NUMBEERS.
'''a = int(input("Enter any no. : "))

squares = [x*x for x in range(a)] # [0, 1, 4, 9, 16]
cube = [x*x*x for x in range (a)]
print(f"This squares of {a} No. :   {squares}")
print(f"This is cube of {a} No. : {cube}")'''

def squares(a):
    return a*a

print(squares(3))