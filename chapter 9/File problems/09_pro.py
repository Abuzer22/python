'''9. Write a program to find out whether a file is identical & matches the content of
another file.'''

with open("this.txt",encoding="utf-8")as f:
    content1 = f.read()

with open("this_copy.txt",encoding="utf-8")as f:
    content2 = f.read()

if(content1 == content2):
    print("This file is identical and matches the content of another file.")

else:
    print("This file is not identical and matches the content of another file.")


