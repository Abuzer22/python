# 3. A spam comment is defined as a text containing following keywords:
# “Make a lot of money”, “buy now”, “subscribe this”, “click this”. Write a program
# to detect these spams.

p1 = "Make a lot of money"
p2 = "Buy now"
p3 = "subscribe this"
p4 = "click this"

msg = input("Enter your msg :")

if((p1 in msg) or (p2 in msg) or (p3 in msg) or(p4 in msg) ):
    print( " Its a spam .")
else :
     print( " This is a good comment .")