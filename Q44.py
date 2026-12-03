# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

import os
filename = input("Enter filename to delete: ")
if os.path.isfile(filename):
    os.remove(filename)
    print("File deleted")
else:
    print("File does not exist")
