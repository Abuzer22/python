# CHAPTER 8 – FUNCTIONS & RECURSIONS

# def fun1():
#     print("Assalamualikum")
# fun1()

# Function Defination.
'''def avg():
    a = int(input("Enter No.1 to find avg : "))
    b = int(input("Enter No.2 to find avg : "))
    c = int(input("Enter No.3 to find avg : "))

    print((a+b+c)//3)

avg() # Function Call.
avg()'''

# Quick Quiz.
# def greet():
#     print("Good Morning Dude.")

# greet()

# TYPE OF FUNCTION IN PYTHON.(1. Built in 2. User defined functions)

def greet(name, ending ="ALLAH HAFIZ"):
    print("ASSALAMUALAIKUM ," + name)
    print(ending)
    return "jii"
a= greet("ABUZER", "Thanks Bhai")
print(a)

