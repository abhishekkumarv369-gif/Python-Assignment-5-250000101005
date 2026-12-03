# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

import os
folder = input("Enter new directory name: ")
if not os.path.exists(folder):
    os.mkdir(folder)
    print("Directory created")
else:
    print("Directory already exists")
