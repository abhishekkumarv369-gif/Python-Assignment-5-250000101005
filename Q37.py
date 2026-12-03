# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

ch = input("Enter starting character: ")
file = open("sample.txt", "r")
for line in file:
    if line.startswith(ch):
        print(line, end="")
file.close()
