# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

word = input("Enter word to search: ")
file = open("sample.txt", "r")
for line in file:
    if word.lower() in line.lower():
        print(line, end="")
file.close()
