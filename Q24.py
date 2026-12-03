# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("rplus_demo.txt", "w")
file.write("Hello Python")
file.close()

file = open("rplus_demo.txt", "r+")
print("Old content:", file.read())
file.seek(0)
file.write("Hi")
file.close()
