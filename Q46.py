# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

import os
folder = input("Enter directory path: ")
if os.path.isdir(folder):
    for name in os.listdir(folder):
        print(name)
else:
    print("Directory not found")
