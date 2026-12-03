# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

import os
old_name = input("Enter text filename: ")
new_name = input("Enter new filename: ")
if os.path.isfile(old_name):
    os.rename(old_name, new_name)
    file = open(new_name, "r")
    print(file.read())
    file.close()
else:
    print("File not found")
