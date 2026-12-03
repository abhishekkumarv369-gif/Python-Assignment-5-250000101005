# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

numbers = [10, 40, 20, 50, 30, 50]
unique = list(set(numbers))
unique.sort()
if len(unique) >= 2:
    print("Second largest =", unique[-2])
else:
    print("Second largest does not exist")
