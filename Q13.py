# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

lines = ["First line\n", "Second line\n", "Third line\n"]
file = open("lines.txt", "w")
file.writelines(lines)
file.close()
print("Lines written successfully")
