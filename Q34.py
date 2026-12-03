# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

n = int(input("Enter a non-negative number: "))
factorial = 1
for i in range(1, n + 1):
    factorial *= i
print("Factorial =", factorial)
