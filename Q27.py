# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("sample.txt", "r")
print("Current position =", file.tell())
file.read(5)
print("Position after reading 5 characters =", file.tell())
file.close()
