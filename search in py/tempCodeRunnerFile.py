if __name__ == '__main__':
    x = int(input("Enter no.1 :"))
    y = int(input("Enter no.2 :"))
    z = int(input("Enter no.3 :"))
    n = int(input("Enter no.4 :"))

# List comprehension
coordinates = [ [i, j, k] 
                for i in range(x + 1) 
                for j in range(y + 1) 
                for k in range(z + 1) 
                if (i + j + k) != n ]

print(coordinates)
print(type(coordinates))