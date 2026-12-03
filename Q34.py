# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

numbers = [10, 20, 30, 40, 50]
position = int(input("Enter index to remove: "))
if 0 <= position < len(numbers):
    numbers.pop(position)
print(numbers)
