# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

a = [1, 2, 3, 4]
b = [3, 4, 5, 6]
common = []
for n in a:
    if n in b and n not in common:
        common.append(n)
print(common)
