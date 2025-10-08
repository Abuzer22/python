# CHAPTER 7 – LOOPS IN PYTHON
'''
print(" For loop starts here.")
# FOR loop.
for i in range (20,100,5):
    print (i)

print(" While loop starts here.")
# while loop.
# i=20
while (i<50):
    print(i)
    i+=5 

abu = [1,45,34,"abu","zer"]
# print abu list vertically.
i=0
while (i<len(abu)):
    print(abu[i])
    i+=1

# print abu list horizentally.

i=0
while (i<len(abu)):
    print(abu[i], end=" ")
    i+=1

# For loop with Continue.

for i in range(4):
    print("printing")
    if i == 2: # if i is 2, the iteration is skipped
        continue # conetinue skip iteration.
    print(i)

# For loop with Break.

for i in range (0,80):
    print(i) # this will print 0,1,2 and 3
    if i==3:
        break

# For loop with Else.

l= [1,7,8]
for item in l:
    print(item, end=" ")
else:
    print("\n done")

# For loop with pass.

l = [1,7,8]
for item in l:
    pass   #without pass, the program will throw an error'''