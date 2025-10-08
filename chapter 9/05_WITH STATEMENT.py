# WITH STATEMENT

f = open("file.txt")
print(f.read())
f.close()

# The same can be written using WITH STATEMENT.

with open("file.txt") as f:
    print(f.read())

# You don't have to explicitly close the file.