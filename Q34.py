# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

word = input("Enter word: ")
file = open("sample.txt", "r")
words = file.read().split()
count = 0
for item in words:
    if item.strip(".,!?;:").lower() == word.lower():
        count += 1
print("Occurrences =", count)
file.close()
