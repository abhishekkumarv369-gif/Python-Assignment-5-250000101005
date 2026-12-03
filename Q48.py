# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

import os
path = input("Enter file path: ")
if os.path.exists(path):
    print("Path exists")
    print("Size =", os.path.getsize(path), "bytes")
else:
    print("Path does not exist")
