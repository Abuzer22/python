'''6.
Write a python function which converts inches to cms.
 cms = inch X 2.54 '''

def inch_to_cms(i):
    return i * 2.54

i = int(input("Enter value in inchs to know cms : "))

print(f"The value in cms is {inch_to_cms(i)}")