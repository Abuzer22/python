# VOICE MODULE OF PYTHON(PROBLEM 3)
import pyttsx3
engine = pyttsx3.init()

# For Mac, If you face error related to "pyobjc" when running the `init()` method :
# Install 9.0.1 version of pyobjc : "pip install pyobjc>=9.0.1"

engine.say("how are you")
engine.runAndWait()
# import os
# #Specify the directory you want to list
# path = '/ABUZER'  # replace with your directory
# #List all files and directories in the specified path
# entries = os.listdir(path)
# #Print each file and directory name
# print(entries)
