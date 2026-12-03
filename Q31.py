# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("sample.txt", "r")
content = file.read().lower()
count = 0
for ch in content:
    if ch in "aeiou":
        count += 1
print("Vowels =", count)
file.close()
