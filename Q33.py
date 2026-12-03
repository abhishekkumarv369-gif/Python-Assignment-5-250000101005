# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

numbers = [10, 20, 30, 20, 40]
value = int(input("Enter element to remove: "))
if value in numbers:
    numbers.remove(value)
print(numbers)
