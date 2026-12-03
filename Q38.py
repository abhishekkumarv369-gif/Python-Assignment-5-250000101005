# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

source = open("sample.txt", "r")
content = source.read()
source.close()

destination = open("uppercase.txt", "w")
destination.write(content.upper())
destination.close()
print("Uppercase content saved")
