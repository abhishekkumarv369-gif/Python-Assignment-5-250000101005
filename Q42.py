# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

import os
filename = input("Enter filename: ")
if os.path.exists(filename):
    print("Name:", os.path.basename(filename))
    print("Size in bytes:", os.path.getsize(filename))
    print("Absolute path:", os.path.abspath(filename))
else:
    print("File does not exist")
