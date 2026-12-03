# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

a = int(input("Enter dividend: "))
b = int(input("Enter divisor: "))
if b != 0:
    remainder = a - (a // b) * b
    print("Remainder =", remainder)
else:
    print("Division by zero is not possible")
