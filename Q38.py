# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

numbers = [1, 2, 2, 3, 4, 3, 5]
unique = []
for n in numbers:
    if n not in unique:
        unique.append(n)
print(unique)
