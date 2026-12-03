# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file1 = open("sample.txt", "r")
content1 = file1.read()
file1.close()

file2 = open("second.txt", "r")
content2 = file2.read()
file2.close()

file3 = open("merged.txt", "w")
file3.write(content1 + "\n" + content2)
file3.close()
print("Files merged")
