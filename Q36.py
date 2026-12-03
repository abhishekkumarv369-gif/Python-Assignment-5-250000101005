# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("sample.txt", "r")
words = file.read().split()
if words:
    longest = words[0]
    for word in words:
        if len(word) > len(longest):
            longest = word
    print("Longest word =", longest)
else:
    print("File is empty")
file.close()
