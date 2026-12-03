# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("sample.txt", "r")
lines = file.readlines()
for line in reversed(lines):
    print(line, end="")
file.close()
