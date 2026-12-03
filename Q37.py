# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

n = abs(int(input("Enter a number: ")))
count = 0
if n == 0:
    count = 1
while n > 0:
    count += 1
    n //= 10
print("Number of digits =", count)
