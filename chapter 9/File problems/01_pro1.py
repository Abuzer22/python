# 1. Write a program to read the text from a given file ‘poems.txt’ and find out whether it contains the word ‘twinkle’.

# with open("file.txt") as f:
#     poem = f.read()
#     if("Twinkle" in poem):
#         print("Twinkle word is present in poem.")
#     else:
#         print("Twinkle word is not present in poem.")

with open("File problems/poems.txt") as f:
    poem = f.read()
    if "Twinkle" in poem:
        print("Twinkle word is present in poem.")
    else:
        print("Twinkle word is not present in poem.")