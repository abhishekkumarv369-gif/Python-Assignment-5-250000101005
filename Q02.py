# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

text = input("Enter a string: ").lower()
count = 0
for ch in text:
    if ch in "aeiou":
        count += 1
print("Vowels =", count)
