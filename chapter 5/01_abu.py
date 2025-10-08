#  DICTIONARY
d = {} # Empty dictionary
marks = { 
"key": "value", 
"harry": "code", 
"marks": "100", 
"list": [1, 2, 9],
"name":"harry" ,
"from":"india" ,
"marks":[92,98,96] 
} 
print(marks["key"])  # Output: "value" 
print(marks["list"])  # Output: [1, 2, 9]
print(marks.values())
marks.update({"harry": "coder" , "key" : "valuable"})
print(marks)
print(marks.get("harry2")) # Prints None
print(marks["marks2"]) # Get an error
