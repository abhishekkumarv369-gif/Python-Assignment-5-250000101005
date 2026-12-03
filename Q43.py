# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

numbers = [10, 20, 30, 40]
value = int(input("Enter element: "))
if value in numbers:
    print("Index =", numbers.index(value))
else:
    print("Element not found")
