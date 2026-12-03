# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

import os
filename = "temporary_demo.txt"
file = open(filename, "w")
file.write("This is a file handling example.")
file.close()

file = open(filename, "r")
print(file.read())
file.close()

if os.path.exists(filename):
    os.remove(filename)
    print("File deleted successfully")
