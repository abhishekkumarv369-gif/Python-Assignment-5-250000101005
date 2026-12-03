# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("aplus_demo.txt", "a+")
file.write("New line in append mode.\n")
file.seek(0)
print(file.read())
file.close()
