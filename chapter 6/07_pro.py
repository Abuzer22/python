# 7. Write a program to find out whether a given post is talking about “Harry” or not.
post = "Assalamualikum , Mera naam ABUZER hai "
# post = input("Enter the post : ")

if ("ABUZER".lower() in post.lower()):
    print("Post is talking about me .")
else:
    print("Post is not talking about me.")