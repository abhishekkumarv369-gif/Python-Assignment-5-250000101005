# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

import os
old_name = input("Enter existing filename: ")
new_name = input("Enter new filename: ")
if os.path.exists(old_name):
    os.rename(old_name, new_name)
    print("File renamed")
else:
    print("File not found")
