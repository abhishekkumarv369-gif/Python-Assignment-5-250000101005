# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

word = input("Enter word to search: ")
file = open("sample.txt", "r")
content = file.read()
if word.lower() in content.lower():
    print("Word exists in file")
else:
    print("Word does not exist")
file.close()
