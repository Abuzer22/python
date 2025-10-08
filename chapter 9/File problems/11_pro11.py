'''11. Write a python program to rename a file to “renamed_by_ python.txt.'''

# From harry who creates a new file.

with open("python.txt","r") as f:
    content = f.read()

with open("renamed_by_python.txt","w") as f:
    f.write(content)

# This is from GPT who rename file.
import os

# original file name
old_name = "poems.txt"

# new file name
new_name = "renamed_by_pythonpoem.txt"

# rename the file
os.rename(old_name, new_name)

print(f"File renamed from {old_name} → {new_name}")
