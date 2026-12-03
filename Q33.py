# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

file = open("sample.txt", "r")
content = file.read()
digits = special = 0
for ch in content:
    if ch.isdigit():
        digits += 1
    elif not ch.isalnum() and not ch.isspace():
        special += 1
print("Digits =", digits)
print("Special characters =", special)
file.close()
